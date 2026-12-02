# Query Parameter


# from fastapi import FastAPI

# app = FastAPI()

# products = [
#     {"id": 1, "name": "iPhone 16", "category": "electronics", "price": 75000},
#     {"id": 2, "name": "Samsung TV", "category": "electronics", "price": 45000},
#     {"id": 3, "name": "Nike Shoes", "category": "fashion", "price": 5000},
#     {"id": 4, "name": "Adidas Shoes", "category": "fashion", "price": 4000}
# ]

# @app.get("/products")
# async def get_products(category: str):
#     result = []

#     for product in products:
#         if product["category"] == category:
#             result.append(product)

#     return result


from fastapi import FastAPI

app = FastAPI()

jobs = [
    {
        "id": 1,
        "title": "Backend Developer Intern",
        "company": "Zoho",
        "location": "Chennai",
        "job_type": "internship",
        "salary": 20000
    },
    {
        "id": 2,
        "title": "Python Developer",
        "company": "Freshworks",
        "location": "Chennai",
        "job_type": "full-time",
        "salary": 45000
    },
    {
        "id": 3,
        "title": "AI Engineer Intern",
        "company": "Blackstraw",
        "location": "Bangalore",
        "job_type": "internship",
        "salary": 25000
    },
    {
        "id": 4,
        "title": "Software Engineer",
        "company": "Amazon",
        "location": "Bangalore",
        "job_type": "full-time",
        "salary": 80000
    },
    {
        "id": 5,
        "title": "Data Analyst Intern",
        "company": "Deloitte",
        "location": "Chennai",
        "job_type": "internship",
        "salary": 15000
    },
    {
        "id": 6,
        "title": "Backend Engineer",
        "company": "Razorpay",
        "location": "Bangalore",
        "job_type": "full-time",
        "salary": 60000
    },
    {
        "id": 7,
        "title": "Python Intern",
        "company": "TCS",
        "location": "Hyderabad",
        "job_type": "internship",
        "salary": 18000
    },
    {
        "id": 8,
        "title": "Software Developer",
        "company": "Microsoft",
        "location": "Hyderabad",
        "job_type": "full-time",
        "salary": 90000
    }
]

# URL /jobs/?location=chennai&type=internship&sal=200

@app.get("/jobs")
async def get_info(
    location: str | None = None,
    job_type: str | None = None, 
    salary: int = 0
):
    result = []
    for job in jobs:
        if location and job["location"] != location:
            continue
        if job_type and job["job_type"] != job_type:
            continue

        if job["salary"] < salary:
            continue

        result.append(job)

    return result
            

