# TaskFlow - Agile & Scrum Board

TaskFlow is a lightweight Flask web application for managing user stories across a product backlog and a sprint backlog. It provides a simple Kanban-style board for tracking work through **To Do**, **In Progress**, and **Done**.

## Features

- Add user stories with a title, description, priority, and optional sprint
- View backlog items in the Product Backlog
- Organize sprint work in a Kanban board
- Move stories between To Do, In Progress, and Done
- Delete stories from the Product Backlog
- View totals for stories and each status
- Store sprint and story data in SQLite

## Tech Stack

- Python 3
- Flask
- SQLite
- HTML and CSS with Jinja templates

## Project Structure

```text
TaskFlow/
|-- app.py
|-- requirements.txt
|-- taskflow.db
|-- templates/
|   `-- index.html
`-- README.md
```

## Prerequisites

- Python 3.7 or newer
- `pip`

## Installation

1. Open a terminal in the project directory:

   ```powershell
   cd "C:\Users\Belsika.A\Desktop\software testing\basic test\Agile and Scrum Fundamentals\TaskFlow"
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell prevents the activation script from running, use Command Prompt:

   ```bat
   .venv\Scripts\activate.bat
   ```

3. Install the dependency:

   ```powershell
   pip install -r requirements.txt
   ```

## Running the Application

Start the Flask development server:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in a browser.

## Initial Data

Running the application for the first time creates `taskflow.db` and the required database tables. It also creates a default sprint:

- **Sprint:** Sprint 1
- **Goal:** Build basic task management features

Stories may remain in the Product Backlog or be assigned to this sprint when they are created.

## Using TaskFlow

1. Enter a user story title and description.
2. Choose a priority: High, Medium, or Low.
3. Optionally assign the story to Sprint 1.
4. Select **Add User Story**.
5. Use the status dropdown to update or move a story.
6. Use **Delete Story** to remove an unassigned story from the Product Backlog.

## Database

TaskFlow uses SQLite and stores data in `taskflow.db`.

### `sprints`

| Column | Type | Description |
| --- | --- | --- |
| id | INTEGER | Primary key |
| name | TEXT | Sprint name |
| goal | TEXT | Sprint goal |

### `stories`

| Column | Type | Description |
| --- | --- | --- |
| id | INTEGER | Primary key |
| title | TEXT | User story title |
| description | TEXT | User story description |
| priority | TEXT | High, Medium, or Low |
| status | TEXT | To Do, In Progress, or Done |
| sprint | TEXT | Assigned sprint name |

## Application Routes

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/` | Display the dashboard and backlogs |
| POST | `/` | Add a user story |
| POST | `/update/<story_id>` | Update a story status |
| POST | `/delete/<story_id>` | Delete a story |

## Development

Flask debug mode is enabled when the application is started with `python app.py`. The server automatically reloads after code changes and is intended for local development only.
