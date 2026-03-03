# ⚡ PCR Hackathon

Welcome to the PCR Hackathon! Your mission: extend and personalize this Flask web application. Complete as many challenges as you can!

## 🏃 Quick Start

```bash
# 1. Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
python3 app.py

# 4. Open your browser
# Visit: http://localhost:5000
```

---

## 🎯 Hackathon Challenges

### 🟢 Beginner Challenges (Start Here!)

| Challenge | Description | File to Edit |
|-----------|-------------|--------------|
| ✏️ Add Your Team Name | Change the default team name to yours | `app.py` |
| 👥 Add Your Team | Add your actual team members with roles & emojis | `app.py` |
| 🎨 Change Page Colours | Modify the CSS colour scheme (edit the CSS variables in `:root`) | `templates/base.html` |
| 📖 About Page | Customise the about page — write about your current ticket, your roadmap, or your team | `templates/about.html` |
| 🐴 Lloyds Horse Logo | Replace the ⚡ thunder emoji in the navigation bar with the Lloyds Horse logo image | Drop the logo into `assets/logos/`, then update the `.logo` div in `templates/base.html` to use an `<img>` tag |
| 🔗 Quick Links | The Quick Links section on the homepage has four cards but they don't link anywhere yet — wire them up so each card navigates to the correct page | Edit `templates/index.html` — wrap each card `<div>` in an `<a href="/route">` tag |

### 🟡 Intermediate Challenges

| Challenge | Description | Hints |
|-----------|-------------|-------|
| 🖼️ Gallery Page | Add real content to the gallery page — screenshots, designs, progress photos | Replace placeholders in `templates/gallery.html`, add images to `assets/images/` |
| 🧭 Navigation Bar | Customise the navigation bar — add links, style active states, make it responsive | Edit `templates/base.html` nav section |
| 🏷️ Add a Group Logo | Add one of the group logos to the nav bar and/or landing page | Drop logo into `assets/logos/`, reference it with `<img src="/assets/logos/logo.png">` |
| 📊 Progress Tracker | The progress page has the full UI but doesn't work yet! There are **2 challenges** to complete — see the **Progress Tracker Walkthrough** section below for step-by-step instructions | `app.py` and `templates/progress.html` |

#### 📊 Progress Tracker — Detailed Walkthrough

The progress page (`templates/progress.html`) is already fully designed — it has a form, a ticket list, and a progress bar — but **nothing actually works yet**. The `/progress` route currently passes empty data to the template.

There are **2 challenges** to complete. Each challenge has numbered steps that tell you **exactly which file to edit and in what order**. Follow the steps in sequence!

---

**🅰 Challenge 1: Make the "Create Work Ticket" form work** (3 steps)

Right now the "Create Work Ticket" form on the progress page does nothing — it has `action="#"` and an `onsubmit` alert that blocks submission. You'll fix this by creating a backend route, wiring up the form, and passing real data to the template.

> **Step 1 of 3 — `app.py`**: Create the `/progress/add` route

1. Open `app.py` and scroll to the comment block that says **"Challenge 1 · Step 1"**
2. Add a new route:
   ```python
   @app.route('/progress/add', methods=['POST'])
   def add_ticket():
       title = request.form.get('title', '')
       assignee = request.form.get('assignee', '')
       if title:
           tickets.append({
               'id': len(tickets) + 1,
               'title': title,
               'assignee': assignee,
               'status': 'todo',
               'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
           })
       return redirect(url_for('progress'))
   ```
3. ✅ Done with Step 1 — now go to `templates/progress.html` for Step 2.

> **Step 2 of 3 — `templates/progress.html`**: Wire up the form

1. Open `templates/progress.html` and find the comment block that says **"Challenge 1 · Step 2"**
2. Find the `<form action="#"` line just below it
3. Change `action="#"` to `action="/progress/add"`
4. Remove the `onsubmit="alert(...); return false;"` part so the form actually submits
5. ✅ Done with Step 2 — now go back to `app.py` for Step 3.

> **Step 3 of 3 — `app.py`**: Update the `/progress` route to pass real data

1. Open `app.py` and find the comment block that says **"Challenge 1 · Step 3"**
2. In the `/progress` route just below it, replace the hardcoded zeros:
   ```python
   total = len(tickets)
   completed = len([t for t in tickets if t['status'] == 'done'])
   percent = int((completed / total) * 100) if total > 0 else 0
   ```
3. Change `tickets=[]` to `tickets=tickets`, and replace `total=0, completed=0, percent=0` with your new variables
4. ✅ Challenge 1 is complete! The form now creates tickets.

---

**🅱 Challenge 2: Make the "Complete" button work** (1 step)

Once tickets appear, each one has a "✓ Complete" button — but the route it POSTs to (`/progress/complete/<id>`) doesn't exist yet.

> **Step 1 of 1 — `app.py`**: Create the `/progress/complete/<id>` route

1. Open `app.py` and find the comment block that says **"Challenge 2"**
2. Add a new route:
   ```python
   @app.route('/progress/complete/<int:ticket_id>', methods=['POST'])
   def complete_ticket(ticket_id):
       for ticket in tickets:
           if ticket['id'] == ticket_id:
               ticket['status'] = 'done'
               break
       return redirect(url_for('progress'))
   ```
3. ✅ Challenge 2 is complete! The progress bar will now fill up as you complete tickets.

---

🎉 **Once both challenges are done**, the progress tracker is fully functional — you can create tickets, assign them to team members, and mark them complete!

### 🔴 Advanced Challenges

| Challenge | Description | Hints |
|-----------|-------------|-------|
| 💾 Persistent Storage | Save tickets & guestbook messages to a JSON file so they survive server restarts | Use Python's `json` module with `open()` |
| 🗄️ Database | Replace in-memory storage with SQLite | Use `sqlite3` or `flask-sqlalchemy` |
| 🔄 Real-time Updates | Live progress bar / guestbook updates without page reload | JavaScript polling with `fetch()` or WebSockets |
| 👤 User Auth | Add login/registration so only team members can manage tickets | Sessions + password hashing |
| 📱 Responsive Design | Make the entire site work beautifully on mobile | CSS media queries, test on your phone |
| 🌐 API Integration | Add weather, quotes, or other external APIs to the site | Use the `requests` library |

### 🌟 Bonus Challenges

- [ ] Add dark/light mode toggle
- [ ] Add emoji reactions to guestbook messages
- [ ] Create a contact form
- [ ] Add page transition animations
- [ ] Implement search/filter on the progress tickets
- [ ] Add drag-and-drop ticket reordering on the progress page
- [ ] Add social media sharing buttons

---

## 📁 Project Structure

```
hackathon_website/
├── app.py                  # Main Flask application (routes, data)
├── requirements.txt        # Python dependencies
├── assets/                 # Static files (served at /assets/)
│   ├── logos/              # Group/team logos
│   └── images/             # Screenshots, gallery images
├── templates/
│   ├── base.html           # Base template (nav, footer, styles)
│   ├── index.html          # Homepage / landing page
│   ├── about.html          # About page
│   ├── guestbook.html      # Guestbook page
│   ├── gallery.html        # Gallery page
│   └── progress.html       # Progress tracker with tickets
└── HACKATHON_README.md     # This file
```

---

## 🔧 Useful Code Snippets

### Adding a New Page

1. Create a new template (e.g., `templates/contact.html`):
```html
{% extends "base.html" %}
{% block title %}Contact Us{% endblock %}
{% block content %}
<div class="card">
    <h1><span class="gradient">Contact Us</span></h1>
    <!-- Your content here -->
</div>
{% endblock %}
```

2. Add a route in `app.py`:
```python
@app.route('/contact')
def contact():
    return render_template('contact.html')
```

3. Add navigation link in `base.html`:
```html
<li><a href="/contact">Contact</a></li>
```

### Adding Images from Assets

```html
<!-- Logo in the nav -->
<img src="/assets/logos/team-logo.png" alt="Team Logo" style="height: 28px;">

<!-- Image in the gallery -->
<img src="/assets/images/screenshot.png" alt="Screenshot">
```

### Handling Form Data

```python
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    # Process the data...
    return redirect(url_for('success'))
```

### Fetching Data from API

```javascript
fetch('/api/tickets')
    .then(response => response.json())
    .then(data => {
        console.log(data.percent + '% complete');
    });
```

---

## 🛠️ Tips for Success

1. **Start Simple** — Get basic features working before adding complexity
2. **Test Often** — Refresh your browser after each change (Cmd+Shift+R on Mac)
3. **Read Errors** — Flask error messages are helpful!
4. **Use Browser DevTools** — F12 / Cmd+Option+I opens developer tools
5. **Collaborate** — Split challenges among team members
6. **Have Fun!** ⚡

---

## 🐛 Troubleshooting

**Server won't start?**
- Activate the virtual environment: `source venv/bin/activate`
- Check Flask is installed: `pip install flask`
- Make sure you're in the `hackathon_website/` directory

**Changes not showing?**
- Hard refresh: Cmd+Shift+R
- Check the terminal for errors
- `debug=True` is already set in `app.py`

**Template errors?**
- Check your Jinja2 syntax: `{{ variable }}` and `{% tag %}`
- Make sure `base.html` is not broken

---

## 📚 Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Jinja2 Templates](https://jinja.palletsprojects.com/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [CSS Tricks](https://css-tricks.com/)

---

Good luck and happy hacking! ⚡
