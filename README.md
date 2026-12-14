TiffinFlow – Smart Lunch Box Ordering System

## 1. Project Overview

TiffinFlow is a smart lunch-box ordering system designed to simplify and manage daily lunch orders.

The system helps customers place lunch-box orders while allowing the kitchen to manage order acceptance, cutoff timings, quantities, and kitchen-wise order totals.

It applies automated validation rules to reduce invalid orders and make the ordering process more organized and reliable.

## 2. Client Problem

Managing daily lunch-box orders can become difficult when orders are received manually.

Some common problems include:

- Customers placing orders after the kitchen's cutoff time.
- Invalid orders with zero or incorrect quantities.
- Difficulty tracking the total number of vegetarian and non-vegetarian lunch boxes.
- Manual calculation of kitchen-wise order requirements.
- Lack of a centralized system to monitor order status.

These problems can lead to confusion, incorrect order quantities, and additional work for kitchen staff.

## 3. Our Solution – TiffinFlow

TiffinFlow provides an automated lunch-box ordering system with validation and order management features.

### Key Features

1. Order Management
- Accepts lunch-box orders.
- Validates customer order quantities.
- Provides accepted or rejected order responses.

2. Automatic Cutoff Validation
- Implements a 10:00 AM order cutoff.
- Rejects orders submitted after the cutoff time.
- Prevents late orders from entering the accepted order flow.

3. Quantity Validation
- Prevents customers from submitting orders with zero lunch boxes.
- Displays appropriate validation messages.

4. Kitchen-wise Order Summary
- Calculates total vegetarian orders.
- Calculates total non-vegetarian orders.
- Helps kitchen staff understand daily preparation requirements.

5. Dashboard and Metrics
- Displays order-related information.
- Helps monitor accepted and rejected orders.
- Provides an organized view of ordering activity.

6. Automated Testing
- Uses Pytest for testing application behavior.
- Uses HTTPX for API testing.
- Includes GitHub Actions for automated workflow execution.

## 4. Before and After Analysis

The following examples demonstrate how TiffinFlow handles situations that require validation.

| Scenario | Before validation | After TiffinFlow |
|---|---|---|
| Zero lunch boxes | Invalid order could proceed without proper validation | Rejected with an error message |
| Order after 10 AM | Cutoff rule needs manual enforcement | Automatically rejected |
| Kitchen order totals | Manual calculation required | Automatically calculated |
| Order status | Requires manual tracking | Accepted/rejected response provided |

### Functional Test Results

Test Case 1: Zero Quantity

Input:
- Vegetarian lunch boxes: 0
- Non-vegetarian lunch boxes: 0

Expected output:

"Please order at least one lunch box."

Result: Order rejected.

Test Case 2: Order After Cutoff

Input:
- Vegetarian lunch boxes: 10
- Order time: After 10:00 AM

Expected output:

"Order rejected. The 10 AM cutoff has passed."

Result: Order rejected.

### Numerical Comparison

| Validation case | Input | System response |
|---|---:|---|
| Empty order | 0 boxes | Rejected |
| Late order | 10 boxes | Rejected |
| Valid quantity | At least 1 box, before cutoff | Subject to other validation rules |

Note: These are functional examples, not measured performance benchmarks. Actual time savings, error reduction percentages, and throughput improvements should be calculated from real test data rather than estimated.

## 5. Technology Stack

### Backend
- Python
- FastAPI
- Pydantic

### Frontend
- Project dashboard and frontend components

### Database
- Database-backed order/event management, where configured in the application.

### Testing
- Pytest
- HTTPX

### Automation
- GitHub Actions

## 6. How to Run the Project

### Prerequisites

Install the following:

- Python 3.10 or later
- Git
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/officiallyRashmi/TiffinFlow.git
```

### Step 2: Open the Project

```bash
cd TiffinFlow
```

Open this folder in Visual Studio Code.

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

Run this command from the directory containing `requirements.txt`:

```bash
pip install -r requirements.txt
```

### Step 5: Start the Backend

Run the FastAPI application using its actual application module:

```bash
uvicorn main:app --reload
```

If your FastAPI entry-point file has a different name or is inside a subfolder, use the corresponding Python module path.

### Step 6: Access the API

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

This opens the FastAPI Swagger documentation, where you can explore and test the available API endpoints.

### Step 7: Run Tests

```bash
pytest
```

## 7. AI Tools Used

- **ChatGPT:** Used for development guidance, understanding programming concepts, debugging assistance, and README documentation.
  
Other AI tools should be added here only if they were actually used during development.

## 8. Project Benefits

- Reduces manual order validation.
- Enforces a fixed ordering deadline.
- Prevents zero-quantity orders.
- Simplifies kitchen-wise order calculations.
- Provides structured order responses.
- Improves organization and visibility of daily lunch orders.

## 9. Future Enhancements

- Customer login and registration.
- Online payment integration.
- Live order tracking.
- Daily and monthly sales reports.
- Notifications for customers and kitchen staff.
- Enhanced dashboard analytics.

## 10. Conclusion

TiffinFlow demonstrates how a simple automated ordering system can improve daily lunch-box order management.

By combining Python, FastAPI, validation rules, automated testing, and dashboard functionality, the project provides a structured approach to handling lunch orders and kitchen requirements.

---

Project Name: TiffinFlow  
Category: Web Application / Order Management System  
Repository: https://github.com/officiallyRashmi/TiffinFlow