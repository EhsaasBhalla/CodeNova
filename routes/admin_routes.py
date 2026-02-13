from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models import db
from models.db import User, ChatSession, Message
from sqlalchemy import func
import logging
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.before_request
def check_admin():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash('You do not have permission to access the admin area.', 'danger')
        return redirect(url_for('chatbot.chat_interface'))

@admin_bp.route('/')
@login_required
def admin_dashboard():
    total_users = User.query.count()
    total_sessions = ChatSession.query.count()
    total_messages = Message.query.count()
    
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_chats = ChatSession.query.order_by(ChatSession.last_updated.desc()).limit(5).all()
    
    return render_template(
        'admin/admin_dashboard.html',
        total_users=total_users,
        total_sessions=total_sessions,
        total_messages=total_messages,
        recent_users=recent_users,
        recent_chats=recent_chats
    )

@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    if current_user.is_authenticated and current_user.is_admin:
        return redirect(url_for('admin.admin_dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.is_admin:
            from flask_login import login_user
            login_user(user)
            flash('Logged in successfully as admin!', 'success')
            return redirect(url_for('admin.admin_dashboard'))
        else:
            flash('Invalid admin credentials or insufficient permissions', 'danger')
    
    return render_template('admin/admin_login.html')

@admin_bp.route('/users')
@login_required
def manage_users():
    if not current_user.is_admin:
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for('chatbot.chat_interface'))
    
    users = User.query.all()
    user_languages = {}

    for user in users:
        most_used_language = (
            db.session.query(Message.language, func.count(Message.language).label('language_count'))
            .join(ChatSession)
            .filter(ChatSession.user_id == user.id)
            .group_by(Message.language)
            .order_by(func.count(Message.language).desc())
            .first()
        )
        user_languages[user.id] = most_used_language[0] if most_used_language else "N/A"

    return render_template('admin/manage_users.html', users=users, user_languages=user_languages)

@admin_bp.route('/users/<int:user_id>/toggle_admin', methods=['POST'])
@login_required
def toggle_admin_status(user_id):
    if current_user.id == user_id:
        flash('You cannot change your own admin status.', 'warning')
        return redirect(url_for('admin.manage_users'))
    
    user = User.query.get_or_404(user_id)
    user.is_admin = not user.is_admin
    db.session.commit()
    
    flash(f'{"Added" if user.is_admin else "Removed"} admin privileges for {user.username}', 'success')
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/user/<int:user_id>/delete', methods=['POST'])
@login_required
def delete_user(user_id):
    if not current_user.is_admin:
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for('admin.manage_users'))
    
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        flash("You cannot delete your own account.", "danger")
        return redirect(url_for('admin.manage_users'))
    
    try:
        db.session.delete(user)
        db.session.commit()
        flash(f"User '{user.username}' deleted successfully.", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Error deleting user: {str(e)}", "danger")
    
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/chats')
@login_required
def chat_logs():
    chat_sessions = ChatSession.query.order_by(ChatSession.last_updated.desc()).all()
    return render_template('admin/chat_logs.html', chat_sessions=chat_sessions)

@admin_bp.route('/chats/<int:session_id>')
@login_required
def view_chat_session(session_id):
    chat_session = ChatSession.query.get_or_404(session_id)
    messages = Message.query.filter_by(chat_session_id=session_id).order_by(Message.timestamp).all()
    
    return render_template(
        'admin/chat_logs.html',
        chat_session=chat_session,
        messages=messages,
        single_session=True
    )

@admin_bp.route('/chats/<int:session_id>/delete', methods=['POST'])
@login_required
def delete_chat_session(session_id):
    chat_session = ChatSession.query.get_or_404(session_id)
    
    try:
        db.session.delete(chat_session)
        db.session.commit()
        flash('Chat session deleted successfully', 'success')
    except Exception as e:
        db.session.rollback()
        logging.error(f"Error deleting chat session: {str(e)}")
        flash('Error occurred while deleting chat session', 'danger')
    
    return redirect(url_for('admin.chat_logs'))
