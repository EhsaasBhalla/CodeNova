from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_babel import _
from flask_login import login_required, current_user
from models import db
from models.db import User
import logging
import os

user_bp = Blueprint('user', __name__, url_prefix='/user')

@user_bp.route('/dashboard')
@login_required
def user_dashboard():
    from models.db import ChatSession, Message
    from sqlalchemy import func

    chat_count = ChatSession.query.filter_by(user_id=current_user.id).count()
    message_count = Message.query.join(ChatSession).filter(ChatSession.user_id == current_user.id).count()
    recent_chats = ChatSession.query.filter_by(user_id=current_user.id).order_by(ChatSession.last_updated.desc()).limit(5).all()

    most_used_language = (
        db.session.query(Message.language, func.count(Message.language).label('language_count'))
        .join(ChatSession)
        .filter(ChatSession.user_id == current_user.id)
        .group_by(Message.language)
        .order_by(func.count(Message.language).desc())
        .first()
    )
    most_used_language = most_used_language[0] if most_used_language else "N/A"

    return render_template(
        'user/user_dashboard.html',
        chat_count=chat_count,
        message_count=message_count,
        recent_chats=recent_chats,
        most_used_language=most_used_language
    )

@user_bp.route('/profile')
@login_required
def user_profile():
    return render_template('user/user_profile.html', user=current_user)

@user_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    if request.method == 'POST':
        username = request.form.get('username', current_user.username)
        email = request.form.get('email', current_user.email)
        password = request.form.get('password')

        if not current_user.check_password(password):
            flash(_('Incorrect password. Please try again.'), 'danger')
            return redirect(url_for('user.settings'))

        try:
            current_user.username = username
            current_user.email = email

            db.session.commit()
            flash(_('Settings updated successfully.'), 'success')
        except Exception as e:
            db.session.rollback()
            logging.error(f"Error updating settings: {str(e)}")
            flash(_('Error updating settings: ') + str(e), 'danger')

    return render_template('user/settings.html', user=current_user)

@user_bp.route('/delete-account', methods=['POST'])
@login_required
def delete_account():
    password = request.form.get('password')
    
    if not password:
        flash('Password is required to delete your account', 'danger')
        return redirect(url_for('user.settings'))
    
    if not current_user.check_password(password):
        flash('Incorrect password', 'danger')
        return redirect(url_for('user.settings'))
    
    try:
        db.session.delete(current_user)
        db.session.commit()
        
        from flask_login import logout_user
        logout_user()
        
        flash('Your account has been successfully deleted', 'success')
        return redirect(url_for('auth.login'))
    except Exception as e:
        db.session.rollback()
        logging.error(f"Error deleting user account: {str(e)}")
        flash('An error occurred while deleting your account', 'danger')
        return redirect(url_for('user.settings'))
