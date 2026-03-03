"""
PCR Hackathon Website
======================
A Flask web application for hackathon teams to customize and extend.

To run: python app.py
Then visit: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime
import json
import os

app = Flask(__name__, static_folder='assets')

# ============================================
# DATA STORAGE (Teams can upgrade to a database!)
# ============================================
messages = []
tickets = []   # Work tickets for the progress tracker
# ============================================
# ✉️ BEGINNER CHALLENGE: Add Your Team Name
# Change "PCR Hackathon" below to your team name.
#
# 👥 BEGINNER CHALLENGE: Add Your Team
# Replace Alice/Bob/Charlie with your actual team
# members, their roles, and their emojis.
# ============================================
team_members = [
    {"name": "Alice", "role": "Developer", "emoji": "👩‍💻"},
    {"name": "Bob", "role": "Designer", "emoji": "🎨"},
    {"name": "Charlie", "role": "Project Lead", "emoji": "🚀"},
]

# ============================================
# ROUTES
# ============================================

@app.route('/')
def home():
    """Home page"""
    return render_template('index.html',
                         team_name="PCR Hackathon",  # ✉️ BEGINNER CHALLENGE: Change this to your team name
                         team_members=team_members)

@app.route('/about')
def about():
    """About page - team info, current ticket, or roadmap"""
    return render_template('about.html')

@app.route('/guestbook')
def guestbook():
    """Guestbook page - view all messages"""
    return render_template('guestbook.html', messages=messages)

@app.route('/guestbook/sign', methods=['POST'])
def sign_guestbook():
    """Add a new message to the guestbook"""
    name = request.form.get('name', 'Anonymous')
    message = request.form.get('message', '')

    if message:
        messages.append({
            'name': name,
            'message': message,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })

    return redirect(url_for('guestbook'))

@app.route('/gallery')
def gallery():
    """Gallery page - showcase images and screenshots"""
    return render_template('gallery.html')

@app.route('/progress')
def progress():
    """Progress page - track work tickets and team progress"""
    # ============================================
    # 📊 CHALLENGE 1 · Step 3 of 3  (file: app.py)
    # ============================================
    # NOTE: Yes, Step 3 appears here ABOVE Step 1 in the file.
    # That's because this code is inside the existing /progress
    # route. Start with Step 1 further down, then come back here
    # for Step 3 after finishing Step 2 in progress.html.
    #
    # GOAL: Pass real ticket data to the template.
    #
    # Right now this route sends empty data (tickets=[],
    # total=0, etc.). Replace the hardcoded values below
    # with real calculations:
    #
    #   total = len(tickets)
    #   completed = len([t for t in tickets if t['status'] == 'done'])
    #   percent = int((completed / total) * 100) if total > 0 else 0
    #
    # Then change:
    #   tickets=[]       →  tickets=tickets
    #   total=0          →  total=total
    #   completed=0      →  completed=completed
    #   percent=0        →  percent=percent
    #
    # ✅ DONE? Challenge 1 is complete! Now move on to
    #    Challenge 2 (scroll down in this file).
    # ============================================
    return render_template('progress.html',
                         tickets=[],
                         team_members=team_members,
                         total=0,
                         completed=0,
                         percent=0)

# ============================================
# 📊 CHALLENGE 1 · Step 1 of 3  (file: app.py)
# ============================================
# GOAL: Create a route to add new tickets.
#
# The form in templates/progress.html will POST
# to /progress/add once you wire it up in Step 2.
#
# What to do:
#   Uncomment / write this route below this comment block:
#
#      @app.route('/progress/add', methods=['POST'])
#      def add_ticket():
#          title = request.form.get('title', '')
#          assignee = request.form.get('assignee', '')
#          if title:
#              tickets.append({
#                  'id': len(tickets) + 1,
#                  'title': title,
#                  'assignee': assignee,
#                  'status': 'todo',
#                  'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#              })
#          return redirect(url_for('progress'))
#
# ✅ DONE? Next go to: templates/progress.html
#    → Look for "CHALLENGE 1 · Step 2 of 3"
# ============================================


# ============================================
# 📊 CHALLENGE 2 · Step 1 of 1  (file: app.py)
# ============================================
# GOAL: Create a route to mark tickets as done.
#
# Each ticket's "✓ Complete" button in progress.html
# already POSTs to /progress/complete/<ticket_id>.
# You just need to create the route that handles it.
#
# What to do:
#   Uncomment / write this route below this comment block:
#
#      @app.route('/progress/complete/<int:ticket_id>', methods=['POST'])
#      def complete_ticket(ticket_id):
#          for ticket in tickets:
#              if ticket['id'] == ticket_id:
#                  ticket['status'] = 'done'
#                  break
#          return redirect(url_for('progress'))
#
# ✅ DONE? That's it! The template already has the Complete
#    button wired to this URL. The progress bar will now
#    fill up as you complete tickets. 🎉
# ============================================

# ============================================
# API ENDPOINTS
# ============================================

@app.route('/api/team')
def api_team():
    """API endpoint - returns team data as JSON"""
    return jsonify({
        'team_name': 'PCR Hackathon',
        'members': team_members,
        'message_count': len(messages)
    })

@app.route('/api/messages')
def api_messages():
    """API endpoint - returns all guestbook messages"""
    return jsonify(messages)

# CHALLENGE: Add an /api/tickets endpoint that returns ticket data as JSON
# Hint: similar to /api/messages above

# ============================================
# CHALLENGE: Add more routes below!
# Ideas:
#   - /contact - Contact form
#   - /api/weather - Weather API integration
# ============================================


if __name__ == '__main__':
    print("⚡ Starting PCR Hackathon Website...")
    print("📍 Visit: http://localhost:5000")
    print("💡 Press Ctrl+C to stop the server")
    app.run(debug=True, port=5000)
