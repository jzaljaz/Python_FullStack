emp_data=[
    {
        "id": 1,
        "title": "Python Developer",
        "company": "ABC Technologies",
        "location": "Kochi",
        "experience": "1-3 Years",
        "salary": "₹4 - ₹6 LPA",
        "job_type": "Full Time",
        "posted_date": "2026-09-20"
    },
    {
        "id": 2,
        "title": "Frontend Developer",
        "company": "Tech Solutions Pvt Ltd",
        "location": "Bangalore",
        "experience": "2-4 Years",
        "salary": "₹5 - ₹8 LPA",
        "job_type": "Full Time",
        "posted_date": "2026-09-19"
    },
    {
        "id": 3,
        "title": "Data Analyst",
        "company": "DataWorks India",
        "location": "Chennai",
        "experience": "0-2 Years",
        "salary": "₹3 - ₹5 LPA",
        "job_type": "Hybrid",
        "posted_date": "2026-09-18"
    },
    {
        "id": 4,
        "title": "Backend Developer",
        "company": "CloudTech Solutions",
        "location": "Hyderabad",
        "experience": "1-3 Years",
        "salary": "₹4.5 - ₹7 LPA",
        "job_type": "Remote",
        "posted_date": "2026-09-17"
    },
    {
        "id": 5,
        "title": "UI/UX Designer",
        "company": "Creative Minds",
        "location": "Mumbai",
        "experience": "2-5 Years",
        "salary": "₹5 - ₹9 LPA",
        "job_type": "Full Time",
        "posted_date": "2026-09-16"
    },
    {
        "id": 6,
        "title": "Java Developer",
        "company": "Innovate Systems",
        "location": "Pune",
        "experience": "1-4 Years",
        "salary": "₹4 - ₹7 LPA",
        "job_type": "Remote",
        "posted_date": "2026-09-15"
    }
]

function populatedata(emp_data){
    let htmldata="";
    for(let i of emp_data){
        htmldata+=`
        <div class="col-md-6 mb-4">
            <div class="card shadow-sm">

                  <div class="card-body">

                    <h4>Python Developer</h4>
                    <h6 class="text-muted">ABC Technologies</h6>

                    <hr>

                    <p><strong>Location:</strong> Kochi</p>
                    <p><strong>Experience:</strong> 1-3 Years</p>
                    <p><strong>Salary:</strong> ₹4 - ₹6 LPA</p>
                    <p><strong>Job Type:</strong> Full Time</p>
                    <p><strong>Posted:</strong> 20 Sep 2026</p>

                    <button class="btn btn-primary">
                        Apply Now
                    </button>

                </div>
                     </div>
        </div>
        `;
    }
    document.getElementById('i').innerHTML=htmldata;
}
populatedata(emp_data)