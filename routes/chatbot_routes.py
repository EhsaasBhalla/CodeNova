from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models import db
from models.db import ChatSession, Message
from datetime import datetime
import os
import logging
import requests
from gtts import gTTS
import base64
import io
import uuid
import time
import detectlanguage
from flask_babel import _
from data.chatbot_responses import CHATBOT_RESPONSES

chatbot_bp = Blueprint('chatbot', __name__, url_prefix='/chatbot')

detectlanguage.configuration.api_key = "f4905209c5d4f9783b4979c8348c5353"

def translate_text(text, target_language='en', source_language=''):
    try:
        supported_languages = ['en', 'es', 'fr', 'de', 'it', 'pt', 'ru', 'zh', 'ja', 'ko', 'ar', 'hi']
        if target_language not in supported_languages:
            logging.warning(f"Unsupported target language: {target_language}")
            return text, source_language

        if source_language and source_language not in supported_languages:
            logging.warning(f"Unsupported source language: {source_language}")
            source_language = ''

        if not source_language:
            logging.debug(f"Detecting language for text: {text}")
            detected_languages = detectlanguage.detect(text)
            if detected_languages and len(detected_languages) > 0:
                source_language = detected_languages[0]['language']
            else:
                logging.error("Failed to detect source language. Defaulting to 'en'.")
                source_language = 'en'

        logging.debug(f"Detected source language: {source_language}")

        api_url = "https://api.mymemory.translated.net/get"
        params = {
            "q": text,
            "langpair": f"{source_language}|{target_language}",
        }

        logging.debug(f"Translating text: {text} from {source_language} to {target_language}")
        response = requests.get(api_url, params=params, timeout=10)
        response.raise_for_status()
        result = response.json()

        if 'responseData' in result and 'translatedText' in result['responseData']:
            translated_text = result['responseData']['translatedText']
            logging.debug(f"Translation successful: {translated_text}")
            return translated_text, source_language
        else:
            logging.error(f"Translation error: {result}")
            return text, source_language

    except requests.exceptions.RequestException as e:
        logging.error(f"Request error during translation: {str(e)}")
        return text, source_language
    except Exception as e:
        logging.error(f"Unexpected error during translation: {str(e)}")
        return text, source_language

def get_bot_response(user_message, language='en'):
    message_lower = user_message.lower()
    user_name = current_user.username if current_user.is_authenticated else "User"
    
    if any(greeting in message_lower for greeting in ['hello', 'hi', 'hey', 'howdy', 'greetings', 'sup']):
        return CHATBOT_RESPONSES["greetings"][0].replace("{user_name}", user_name)
    elif any(farewell in message_lower for farewell in ['bye', 'goodbye', 'see you', 'cya', 'later', 'adios']):
        return CHATBOT_RESPONSES["farewells"][0].replace("{user_name}", user_name)
    elif 'name' in message_lower:
        return CHATBOT_RESPONSES["name"]
    elif 'language' in message_lower or 'languages' in message_lower:
        return CHATBOT_RESPONSES["languages"]
    elif 'help' in message_lower:
        return CHATBOT_RESPONSES["help"]
    elif 'thank' in message_lower:
        return CHATBOT_RESPONSES["thank"]
    elif 'weather' in message_lower:
        return CHATBOT_RESPONSES["weather"]
    elif 'joke' in message_lower:
        return CHATBOT_RESPONSES["joke"]
    elif 'python' in message_lower:
        if 'features' in message_lower or 'basics' in message_lower:
            return CHATBOT_RESPONSES["python_features"]
        elif 'strings' in message_lower:
            return CHATBOT_RESPONSES["python_strings"]
        elif 'lists' in message_lower:
            return CHATBOT_RESPONSES["python_lists"]
        elif 'control structures' in message_lower or 'loops' in message_lower:
            return CHATBOT_RESPONSES["python_control_structures"]
        else:
            return CHATBOT_RESPONSES["python"]
    elif 'c++' in message_lower or 'cpp' in message_lower:
        return CHATBOT_RESPONSES["cpp_basics"]
    elif 'java' in message_lower:
        return CHATBOT_RESPONSES["java_basics"]
    elif 'html' in message_lower:
        return CHATBOT_RESPONSES["html_basics"]
    elif 'c ' in message_lower or ' c' in message_lower:
        return CHATBOT_RESPONSES["c_basics"]
    elif 'software concepts' in message_lower or 'sc concepts' in message_lower:
        return CHATBOT_RESPONSES["software_concepts"]
    else:
        return CHATBOT_RESPONSES["default"].replace("{user_name}", user_name)

@chatbot_bp.route('/')
@login_required
def chat_interface():
    active_session_id = session.get('active_chat_session')
    active_session = None
    
    if active_session_id:
        active_session = ChatSession.query.filter_by(id=active_session_id, user_id=current_user.id).first()
    
    if not active_session:
        active_session = ChatSession(
            user_id=current_user.id,
            title="New Chat",
            language='en'
        )
        db.session.add(active_session)
        db.session.commit()
        session['active_chat_session'] = active_session.id
    
    user_chat_sessions = ChatSession.query.filter_by(user_id=current_user.id).order_by(ChatSession.last_updated.desc()).all()
    messages = Message.query.filter_by(chat_session_id=active_session.id).order_by(Message.timestamp).all()
    
    return render_template(
        'chatbot/chat_interface.html',
        active_session=active_session,
        chat_sessions=user_chat_sessions,
        messages=messages
    )

@chatbot_bp.route('/process', methods=['POST'])
@login_required
def process_message():
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        language = data.get('language', 'en')
        session_id = data.get('session_id', session.get('active_chat_session'))

        if not user_message:
            return jsonify({"error": _("Message is required")}), 400

        if not session_id:
            chat_session = ChatSession(
                user_id=current_user.id,
                language=language
            )
            db.session.add(chat_session)
            db.session.commit()
            session_id = chat_session.id
            session['active_chat_session'] = session_id
        else:
            chat_session = ChatSession.query.get(session_id)
            if not chat_session or chat_session.user_id != current_user.id:
                return jsonify({"error": _("Invalid chat session")}), 403

        if chat_session.language != language:
            chat_session.language = language

        original_message = user_message
        translated_message = user_message

        detected_language = 'en'
        if language != 'en':
            try:
                translated_message, detected_language = translate_text(user_message, 'en')
            except Exception as e:
                logging.error(f"Translation error: {str(e)}")

        user_msg = Message(
            chat_session_id=session_id,
            content=user_message,
            original_content=original_message if translated_message != user_message else None,
            is_from_user=True,
            language=detected_language
        )
        db.session.add(user_msg)

        bot_response_en = get_bot_response(translated_message)
        bot_response = bot_response_en

        if language != 'en':
            try:
                bot_response, _ = translate_text(bot_response_en, language)
            except Exception as e:
                logging.error(f"Translation error for bot response: {str(e)}")

        bot_msg = Message(
            chat_session_id=session_id,
            content=bot_response,
            original_content=bot_response_en if bot_response != bot_response_en else None,
            is_from_user=False,
            language=language
        )
        db.session.add(bot_msg)

        chat_session.last_updated = datetime.utcnow()
        if not chat_session.title or chat_session.title == "New Chat":
            chat_session.title = user_message[:50] + ('...' if len(user_message) > 50 else '')

        db.session.commit()

        return jsonify({
            "user_message": user_message,
            "bot_response": bot_response,
            "session_id": session_id
        })

    except Exception as e:
        db.session.rollback()
        logging.error(f"Error in processing message: {str(e)}")
        return jsonify({"error": _("An error occurred while processing your message")}), 500

@chatbot_bp.route('/text-to-speech', methods=['POST'])
@login_required
def text_to_speech():
    try:
        data = request.json
        text = data.get('text', '')
        language = data.get('language', 'en')
        
        if not text:
            return jsonify({"error": "Text is required"}), 400
        
        tts = gTTS(text=text, lang=language, slow=False)
        
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        
        audio_data = base64.b64encode(fp.read()).decode('utf-8')
        
        return jsonify({"audio_data": audio_data})
    
    except Exception as e:
        logging.error(f"TTS error: {str(e)}")
        return jsonify({"error": "Error generating speech"}), 500

@chatbot_bp.route('/history')
@login_required
def chat_history():
    search_query = request.args.get('search', '').strip()
    if search_query:
        chat_sessions = ChatSession.query.filter(
            ChatSession.user_id == current_user.id,
            ChatSession.title.ilike(f"%{search_query}%")
        ).order_by(ChatSession.last_updated.desc()).all()
    else:
        chat_sessions = ChatSession.query.filter_by(user_id=current_user.id).order_by(ChatSession.last_updated.desc()).all()
    
    return render_template('chatbot/chat_history.html', chat_sessions=chat_sessions, search_query=search_query)

@chatbot_bp.route('/session/<int:session_id>')
@login_required
def view_session(session_id):
    chat_session = ChatSession.query.filter_by(id=session_id, user_id=current_user.id).first_or_404()
    session['active_chat_session'] = session_id
    return redirect(url_for('chatbot.chat_interface'))

@chatbot_bp.route('/session/<int:session_id>/delete', methods=['POST'])
@login_required
def delete_session(session_id):
    chat_session = ChatSession.query.filter_by(id=session_id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(chat_session)
        db.session.commit()
        
        if session.get('active_chat_session') == session_id:
            session.pop('active_chat_session', None)
            
        flash('Chat session deleted successfully', 'success')
    except Exception as e:
        db.session.rollback()
        logging.error(f"Error deleting chat session: {str(e)}")
        flash('Error occurred while deleting chat session', 'danger')
    
    return redirect(url_for('chatbot.chat_history'))

@chatbot_bp.route('/session/new', methods=['POST'])
@login_required
def new_session():
    try:
        new_chat = ChatSession(
            user_id=current_user.id,
            title="New Chat",
            language='en'
        )
        db.session.add(new_chat)
        db.session.commit()
        
        session['active_chat_session'] = new_chat.id
        
        return redirect(url_for('chatbot.chat_interface'))
    except Exception as e:
        db.session.rollback()
        logging.error(f"Error creating new chat session: {str(e)}")
        flash('Error creating new chat session', 'danger')
        return redirect(url_for('chatbot.chat_interface'))

@chatbot_bp.route('/translator')
@login_required
def translator():
    return render_template('chatbot/translator.html')

@chatbot_bp.route('/translate', methods=['POST'])
@login_required
def translate_api():
    try:
        data = request.json
        text = data.get('text', '')
        target_language = data.get('target_language', 'en')
        source_language = data.get('source_language', '')

        if not text:
            return jsonify({"error": "Text is required"}), 400

        translated_text, detected_source_language = translate_text(text, target_language, source_language)

        return jsonify({
            "translated_text": translated_text,
            "source_language": detected_source_language,
            "target_language": target_language
        })

    except Exception as e:
        logging.error(f"Translation API error: {str(e)}")
        return jsonify({"error": "Error translating text"}), 500

@chatbot_bp.route('/voice')
@login_required
def voice_chat():
    active_session_id = session.get('active_chat_session')
    active_session = None
    
    if active_session_id:
        active_session = ChatSession.query.filter_by(id=active_session_id, user_id=current_user.id).first()
    
    if not active_session:
        active_session = ChatSession(
            user_id=current_user.id,
            title="Voice Chat",
            language='en'
        )
        db.session.add(active_session)
        db.session.commit()
        session['active_chat_session'] = active_session.id
    
    messages = Message.query.filter_by(chat_session_id=active_session.id).order_by(Message.timestamp).all()
    
    return render_template(
        'chatbot/voice_chat.html',
        active_session=active_session,
        messages=messages
    )

@chatbot_bp.route('/session/<int:session_id>/rename', methods=['POST'])
@login_required
def rename_session(session_id):
    new_title = request.form.get('new_title', '').strip()
    if not new_title:
        flash('Chat title cannot be empty.', 'danger')
        return redirect(url_for('chatbot.chat_interface'))

    chat_session = ChatSession.query.filter_by(id=session_id, user_id=current_user.id).first_or_404()
    chat_session.title = new_title
    db.session.commit()
    flash('Chat renamed successfully.', 'success')
    return redirect(url_for('chatbot.chat_interface'))
