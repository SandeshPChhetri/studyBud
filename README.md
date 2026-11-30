StudyBud – Study & Community Web Application

StudyBud is a Django-based web application designed to provide a collaborative learning environment where users can connect, discover study rooms, discuss topics, and engage with a learning community.

🚀 Features
User Authentication: User registration, login, and logout functionality.
Study Rooms: Create and participate in topic-based study rooms.
Room Discovery: Browse and discover study rooms based on different topics.
Search Functionality: Search for relevant study rooms and topics.
Recent Activity: View recent community activities and interactions.
Responsive Interface: Customized frontend styling for an improved user experience.
Interactive Frontend: JavaScript interactions integrated with Django templates.

🛠️ Tech Stack
Technology	Purpose
HTML5	Page structure
CSS3	Styling and layout
JavaScript	Frontend interactions
Python / Django	Backend development
SQLite	Database management

📂 Project Structure
text
studybud/
├── base/               # Main Django application
├── prac/               # Additional project files
├── static/             # CSS, JavaScript and static assets
├── templates/          # Django HTML templates
├── manage.py           # Django management utility
├── requirements.txt    # Python dependencies
├── Pipfile             # Pipenv dependency configuration
├── Pipfile.lock        # Locked dependency versions
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone https://github.com/SandeshPChhetri/studyBud.git
cd studybud

2. Create a virtual environment
bash
python -m venv venv

3. Activate the virtual environment

Windows:

bash
venv\Scripts\activate

4. Install dependencies
bash
pip install -r requirements.txt

5. Apply database migrations
bash
python manage.py migrate

6. Run the development server
bash
python manage.py runserver


Open your browser and visit:

http://127.0.0.1:8000/

💡 Key Highlights
Developed a full-stack study and community web application using Django.
Implemented user authentication and topic-based study room functionality.
Built room discovery, search, and recent activity features.
Integrated Django's server-side rendering with HTML, CSS, and JavaScript.
Customized frontend layouts and styling to enhance usability and visual presentation.
🎓 Project Information

Developed as part of academic coursework at Khwopa College of Engineering.

👨‍💻 Author

Developed as an academic project with a focus on web development, backend integration, and collaborative learning.