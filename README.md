# Household Services Application 
## Modern Application Development - II, Jan 2025



> ### **My Details**

**Name:** Sneha Sarkar

**Roll Number:** 23f2004880

**Student Mail:** 23f2004880@ds.study.iitm.ac.in

**About Me:** I have always been passionate about coding since the time I was introduced to this programming world. I started my coding journey at the age of 13 with HTML. Later, at the age of 14 I was introduced to the programming language Java and hence tried to master myself in this language for 6 years. And therefore, I have a strong grip of Data Structures and Algorithms in this language.
Description 
A platform for customers and service professionals to interact with each other where a customer can request service to a particular professional. 


> ### **Technologies Used**

+ **Flask:** A lightweight Python web framework for building web applications.
+ **Flask-Security:** Authentication (token-based).
+ **SQLite3:** A serverless, self-contained SQL database engine for storing application data.
+ **SQLAlchemy:** An ORM library for Python that provides a high-level interface for database operations
+ **Chart.js:** Create interactive data visualizations and charts.
+ **Redis:** Used as a message broker for Celery tasks and for caching. 
+ **HTML:** The markup language for structuring web content.
+ **JavaScript (JS):** A scripting language for adding interactivity and dynamic behavior to web pages.
+ **JavaScript (Vue.js):** Add interactivity and create a reactive frontend. 
+ **Celery:** Schedule and manage background tasks asynchronously. 
+ **JQuery:** A fast, lightweight JavaScript library that simplifies HTML document traversal, event handling, and animation.
+ **CSS:** A stylesheet language for controlling the appearance and layout of web pages.
+ **Datetime:** A Python module for handling and manipulating date and time information.
+ **Flask-RESTful:** An extension for building REST APIs in Flask with ease.


> ### **DB Schema Design**

![ERD](DB_Schema.png)


> ### **API Design**

![API](API_Design.png)


> ### **Architecture** 

+ The main **household_services_23f2004880** folder lies in the root directory of the zip.
+ The **backend** & **frontend** folders and the **MAD_II_Project_Report.pdf** file resides inside the **household_services_23f2004880** folder.
+ The **app.py**, **config.py**, **create_initial_data.py**, **models.py** and **routes.py** files, and the **templates** and **instance** folders reside inside the **backend** folder.
+ The **templates** folder contains the **index.html** file.
+ The **instance** folder has the **database.sqlite3** file.
+ The **frontend** folder contains the **public** and **src** folders which further contains **index.html** file and **router**, **services** & **views** folders, and **App.vue** & **main.js** files, respectively.
+ The **router**, **services** and **views** folders contains **index.js** file, **api.js** file, and **Login.vue**, **Register.vue**, **Admin.vue**, **Customer.vue**, **Professional.vue**, & **Statistics.vue** vue files, respectively. 


> ### **Features**

+ The **Flag** and **Unflag** features allow the admins to flag inappropriate customers or professionals when found so and unflag them when the issue is resolved, and the **Verify** & **View Details** buttons allows the admin to view new professional details and verify them.
+ The **Request** feature allows the customers to send a service request to the professionals.
+ The **Mark as Completed** feature allows the professionals to inform the customers about the completion of the service task.
+ The **Pay & Rate** feature allows the customers to pay the professionals after work completion and officially declare the completion of service tasks.


> ### **Video**

The link for the video is here.

[**MAD II Project Video**](https://drive.google.com/file/d/1B_UU3UX-VT1QqVMcJd3yh6Tyt981FgKc/view?usp=drive_link)
