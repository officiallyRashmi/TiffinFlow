# TiffinFlow – Lunch Order Management System

**Project for:** Annapoorna Tiffin Centre  
**Project:** Brief 3 – Lunch Orders  
**Live Application:** https://tiffinflow-t4m6.netlify.app  
**Backend API:** https://tiffinflow-e770.onrender.com  
**GitHub Repository:** https://github.com/officiallyRashmi/TiffinFlow

## 1. Client Problem

Annapoorna Tiffin Centre handles approximately **250 lunch boxes per day** for offices. Orders are received through WhatsApp before 10:00 AM. The manager manually counts vegetarian and non-vegetarian orders and communicates the quantities to two kitchens.

This manual process creates problems:
- Incorrect order counts.
- Food shortages or wastage.
- Time spent manually calculating quantities.
- Difficulty coordinating requirements between two kitchens.
- Late orders needing manual checking.

The client brief indicates that approximately **1 day in 20** has an incorrect count, resulting in around **15 boxes being wasted or falling short** on such a day. Each box costs approximately **₹80**.

## 2. What I Built – TiffinFlow

TiffinFlow is a web-based lunch order management application that collects office orders, validates them and displays kitchen-wise totals.

### Main Features

- Office order submission with office name, kitchen selection, vegetarian and non-vegetarian quantities.
- Strict 10:00 AM cutoff enforced by backend validation.
- Orders submitted after 10:00 AM are rejected.
- Zero-quantity orders are rejected.
- Kitchen dashboard displays accepted orders and vegetarian/non-vegetarian totals.
- Orders are stored in an SQLite database.
- Automated tests verify important application behaviour.
- GitHub Actions runs the test workflow on repository updates.

### Application Links

- **Order page:** https://tiffinflow-t4m6.netlify.app
- **Kitchen dashboard:** https://tiffinflow-t4m6.netlify.app/kitchen.html
- **Backend API documentation:** https://tiffinflow-e770.onrender.com/docs

## 3. Before and After – Business Value

### Before TiffinFlow

- Approximately 250 lunch boxes handled daily.
- Manual order counting and kitchen communication.
- One incorrect-count day in every 20 working days.
- Approximately 15 boxes wasted or falling short on an error day.
- Cost per box: ₹80.

**Estimated loss on an error day:**

15 boxes × ₹80 = **₹1,200**

Assuming 20 working days and one error day:

₹1,200 × 1 error day = **₹1,200 estimated loss per 20 working days.**

### After TiffinFlow

- Orders are collected digitally.
- The 10:00 AM cutoff is automatically enforced.
- Invalid and late orders are rejected.
- Kitchen-wise vegetarian and non-vegetarian totals are calculated automatically.
- The dashboard gives the manager a clear view of accepted orders.

### Illustrative Savings Projection

Assuming TiffinFlow helps reduce the estimated counting-related loss by 80%:

- Estimated monthly loss before: ₹1,200
- Assumed reduction: 80%
- Projected monthly savings: ₹1,200 × 80% = **₹960**
- Projected annual savings: ₹960 × 12 = **₹11,520**

*These savings are projections based on the client brief and an assumed 80% reduction. They are not measured results.*

## 4. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Database | SQLite |
| Testing | Pytest, HTTPX |
| CI/CD | GitHub Actions |
| Frontend deployment | Netlify |
| Backend deployment | Render |

## 5. How to Use the Application

### For an Office

1. Open the TiffinFlow order page.
2. Enter the office name.
3. Select the assigned kitchen.
4. Enter vegetarian and non-vegetarian lunch box quantities.
5. Submit the order before 10:00 AM.
6. The application validates the order and displays its status.

Orders submitted after 10:00 AM are rejected.

### For the Kitchen Manager

1. Open the Kitchen Dashboard.
2. View the accepted orders.
3. Check the vegetarian and non-vegetarian totals.
4. Use the totals to understand the lunch preparation requirements for each kitchen.

## 6. Running the Project Locally

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code

### Clone the repository

```bash
git clone https://github.com/officiallyRashmi/TiffinFlow.git
cd TiffinFlow
```

### Install backend dependencies

```bash
pip install -r requirements.txt
```

### Start the backend

```bash
uvicorn main:app --app-dir backend --reload
```

Open the API documentation at:

```text
http://127.0.0.1:8000/docs
```

Open the frontend by running the HTML files in the `frontend` folder using a local web server. The frontend should be configured to communicate with the local backend.

### Run automated tests

```bash
pytest
```

## 7. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/orders` | Retrieve orders |
| GET | `/kitchen-totals` | Retrieve kitchen-wise totals |
| POST | `/orders` | Submit a new order |

## 8. AI Tools Used

**ChatGPT** was used for:
- Understanding the project requirements.
- Planning the application structure.
- Getting guidance on frontend and backend development.
- Understanding code and debugging errors.
- Preparing documentation and presentation content.

The application code was reviewed and tested during development. GitHub was used for version control and GitHub Actions for automated testing.

## 9. Conclusion

TiffinFlow provides a simple digital approach to managing daily lunch orders for Annapoorna Tiffin Centre. It reduces manual counting work, enforces the ordering deadline and provides kitchen-wise quantity summaries to support better preparation planning.

The project demonstrates frontend development, backend API development, database integration, validation, automated testing and cloud deployment.