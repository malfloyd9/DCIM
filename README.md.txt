# ⚡ DCIM-Vision: AI-Powered Infrastructure Management

A high-performance Data Center Infrastructure Management (DCIM) tool designed for automated inventory tracking, spatial forecasting, and AI-assisted Change Request (CR) processing.

## 🚀 Core Vision
- **Visual Grid Layout:** X/Y coordinate-based data center floor mapping.
- **Smart Pathfinding:** Automated cable run calculations (A* Algorithm) between racks and network nexus.
- **Automated Inventory:** Real-time tracking of cables, SFPs, and rack units with threshold-based reorder alerts.
- **AI Agent Integration:** Automated parsing of Change Requests (CRs) to generate Bill of Materials (BOM) and cable labels.

## 🛠 Tech Stack (Planned)
- **Backend:** Python / FastAPI / SQLAlchemy
- **Database:** SQLite (Local-first)
- **Frontend:** React / Tailwind CSS / Lucide Icons
- **Logic:** Custom pathfinding and forecasting modules

## 📂 Project Structure
- `/docs`: Architecture blueprints and schema definitions.
- `/backend`: API and logic engines.
- `/frontend`: Dashboard and visualization UI.
- `/scripts`: One-off utility bots (CR readers, label generators).

## 📝 License
MIT