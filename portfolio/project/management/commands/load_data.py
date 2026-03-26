from django.core.management.base import BaseCommand
from experience.models import Experience
from project.models import Project, ProjectImage, TopicsLearnedList


class Command(BaseCommand):
    help = 'Loads initial experience and project data into the database'

    def handle(self, *args, **options):
        self.load_experiences()
        self.load_projects()
        self.stdout.write(self.style.SUCCESS('Successfully loaded all data.'))

    def load_experiences(self):
        experiences = [
            {
                'year': 2018,
                'title': 'Education',
                'company': 'University of Georgia',
                'location': 'Athens',
                'type': 'Bachelor of Science',
                'date_range': 'Aug. 2018 - May 2022',
                'description': 'Major in Computer Science<br>Minor in Chinese Language and Literature<br>Certificate in Applied Data Science<br>GPA: 3.70',
                'link': 'https://www.uga.edu/',
                'icon': 'fa fa-graduation-cap',
            },
            {
                'year': 2019,
                'title': 'Computer Technician and Sales',
                'company': 'Experimax',
                'location': 'Athens',
                'type': 'Part-Time',
                'date_range': 'Oct. 2019 - Mar. 2020',
                'description': 'Fixed hardware issues by disassembling hardware/replacing parts and fixed software issues through troubleshooting and research for different electronics such as phones and laptops.',
                'link': 'https://www.experimax.com/',
                'icon': 'fa fa-briefcase',
            },
            {
                'year': 2020,
                'title': 'Covid-19 Mapping Volunteer',
                'company': 'GroundBreakers',
                'location': 'Remote',
                'type': 'Volunteer',
                'date_range': 'Jun. 2020 - Aug. 2020',
                'description': 'Collected healthcare/covid-19 resources from various data sources and manipulated data into excel sheets to use in the database for an covid resource map.',
                'link': 'https://groundbreakershub.org/',
                'icon': 'fa fa-heart',
            },
            {
                'year': 2021,
                'title': 'Application Engineer',
                'company': 'MR Systems',
                'location': 'Norcross',
                'type': 'Internship',
                'date_range': 'May 2021 - Aug. 2021',
                'description': 'Wrote scripts using different programming languages like Visual Basic to program different tasks in HMI softwares (Ignition, Aveva)  and created user interfaces to be used in production.',
                'link': 'https://www.mrsystems.com/',
                'icon': 'fa fa-briefcase',
            },
            {
                'year': 2021,
                'title': 'Quinn Research Group: Web Developer',
                'company': 'University of Georgia',
                'location': 'Remote',
                'type': 'Research Assistant',
                'date_range': 'July 2021 - Current',
                'description': 'Developing a website called CiliaWeb as a platform for researchers to analyze ciliary motion using an React UI library, Ant Design, as the frontend and Express, Prisma and MySQL as the backend',
                'link': 'https://quinngroup.github.io/nsf-career.html',
                'icon': 'fa fa-group',
            },
            {
                'year': 2021,
                'title': 'Information Technology Contractor',
                'company': 'Aruna Bio',
                'location': 'Athens',
                'type': 'Internship',
                'date_range': 'Nov. 2021 - Current',
                'description': '',
                'link': 'https://www.arunabio.com/',
                'icon': 'fa fa-briefcase',
            },
            {
                'year': 2021,
                'title': 'Citizen Science Project: Web Developer',
                'company': 'University of Georgia',
                'location': 'Remote',
                'type': 'Research Assistant',
                'date_range': 'Dec. 2021 - Current',
                'description': '',
                'link': 'https://scalingupmarshscience.marsci.uga.edu/index/signin.html',
                'icon': 'fa fa-briefcase',
            },
        ]

        for exp_data in experiences:
            obj, created = Experience.objects.get_or_create(
                title=exp_data['title'],
                company=exp_data['company'],
                defaults=exp_data,
            )
            if created:
                self.stdout.write(self.style.SUCCESS(
                    f'  Created experience: {obj.title} at {obj.company}'
                ))
            else:
                self.stdout.write(f'  Experience already exists: {obj.title} at {obj.company}')

    def load_projects(self):
        projects = [
            {
                'fields': {
                    'title': 'GalleryApp',
                    'year': 2019,
                    'technology': 'Java, JavaFX',
                    'class_event': 'Software Development Class',
                    'github_link': '',
                    'project_link': '',
                    'disclaimer': 'Project repository is not available publicly. Contact me for more information!',
                    'role': 'Full Stack Developer',
                    'description': 'This project used Java for the backend and used JavaFX as the frontend of this application. It allowed users to search images from a Spotify API to pull up images related to the user\'s keywords with a functional loading bar.',
                    'experience': 'This project was my very first experience with seeing how an application looks like with an working interface. All my classes and projects before this point were all projects ran on the command line so this was an exciting project for me to work on. This project also taught me about using APIs and JSON.',
                    'reflection': 'I learned a lot about the importance of reading documentation from this project. I read a lot of documentation trying to learn and implement JavaFX. While this was an extremely simple project, it helped me see more possibilities and tools that I could use to create which motivated me to continue to learn.',
                    'improvements': 'Since this was an class assignment that gave specific instructions and did not allow the student to be creative, there really is not much input I could give for improvements since this is more of an learning project.',
                },
                'main_image': 'static/resources/project_images/java_YziVWSmKWg.png',
                'images': [
                    'static/resources/project_images/java_Ue77VJvw64.png',
                    'static/resources/project_images/java_NXY1Q1x78U.png',
                ],
                'topics': ['Java', 'JavaFX', 'Spotify API'],
            },
            {
                'fields': {
                    'title': 'GamePop',
                    'year': 2020,
                    'technology': 'PHP, CSS, HTML, Javascript, MYSQL',
                    'class_event': 'Web Development Class',
                    'github_link': '',
                    'project_link': '',
                    'disclaimer': 'Project repository is not available publicly. Contact me for more information!',
                    'role': 'Full Stack Developer',
                    'description': 'We created a simple ecommerce game website that allowed customers to purchase games. This was all created in vanilla HTML/CSS and Javascript and we used PHP as the backend language while using MYSQL as the database to pull in all the books.',
                    'experience': 'This was my very first experience creating a website. I designed the UI/UX and learned the basics of CSS, HTML and Javascript while implementing most of the frontend in this project. I also learned PHP and worked on the backend to implement the log out functionality and cart page button and calculation functionalities. My team was also learning together on how to use Git, so needless to say there were times where someone overwrote my code and merge conflicts.',
                    'reflection': 'I felt extremely proud in the end of how I made the project looked with limited knowledge. I also learned how to work with PHP and while it was brief, it gave me a rough idea of how requests were made from the database to the frontend.',
                    'improvements': 'There was some bugs that could be fixed and the frontend could definitely look much better, but this will be one of the projects where I would fondly look back and see where I started from.',
                },
                'main_image': 'static/resources/project_images/chrome_4MDq3SVz49.png',
                'images': [
                    'static/resources/project_images/chrome_p3uxGvsGj1.png',
                    'static/resources/project_images/chrome_rF1Gz2GF9M.png',
                    'static/resources/project_images/chrome_noZvSOrzLF.png',
                    'static/resources/project_images/chrome_C0gZYTFABz.png',
                    'static/resources/project_images/chrome_c7eiMVb6Am.png',
                    'static/resources/project_images/chrome_ocj94GFRFZ.png',
                    'static/resources/project_images/chrome_X7QE9cakUD.png',
                ],
                'topics': ['HMTL', 'CSS', 'PHP', 'Xampp', 'MySQL', 'Javascript', 'Flexbox'],
            },
            {
                'fields': {
                    'title': 'EnvAM',
                    'year': 2021,
                    'technology': 'Django, Python, Bootstrap, HTML, CSS, Javascript, Google Cloud',
                    'class_event': 'Data Science I',
                    'github_link': 'https://github.com/ChinZhang/EnvAM',
                    'project_link': 'http://envam.tech/',
                    'disclaimer': '',
                    'role': 'Full Stack Developer',
                    'description': 'For this project, we chose our topic and our team decided to create a project that compared correlations between environmental variables using linear regression. Our main goal in this class was to learn how to clean data and apply some of the models we learned from our data science class using real data.',
                    'experience': 'For this project, I designed the UI/UX, created most of the frontend using Bootstrap, worked on the backend, incorporated everyone\'s individual code into the project and deployed the project. I introduced the idea of frameworks to my groupmates, and I made the decision to use Django since we were using Python in our script. I created very clear documentation on how to run the project but unfortunately, most of my groupmates did not work directly on the repo since they did not end up learning the framework and this caused me to have to piece together everyone\'s work into the project.\n\nOne of my groupmates created the React map but did not do in the framework so I figured out how React and Node.js worked and how to incorporate it into Django. I also figured out how to incorporate another groupmate\'s MYSQL database file since they did not learn how to use models in Django to create the database. Unfortunately, we did not end up using the database since my other group member who wrote the code to do the analysis on the data wrote his code in Jupiter Notebook and pulled the data from a csv file instead of the database. \n\nFor the backend, I worked on the functionality for compare per country using Python and returning of the images plotted by our functions into the frontend.',
                    'reflection': 'This project taught me a lot of patience with dealing with team members since everyone\'s skill levels were different. I was accommodating and did the best I could in this project even though it was just for a class project. Overall, I learned a lot from this project and was proud of us since we ended up being the only group in the class to create a website where the teacher and class can access.',
                    'improvements': 'To me, this project was lacking in data. I felt like there could be more interesting data variables that could have been compared. The current variables felt redundant to me. Another idea I had was an multilinear regression line to compare more variables. This project could also be more efficient if we had established a database instead of reloading from the csv file every single time calculations were done.',
                },
                'main_image': 'static/resources/project_images/intro.png',
                'images': [
                    'static/resources/project_images/map.png',
                    'static/resources/project_images/compare_correlations.png',
                    'static/resources/project_images/compare_per_country.png',
                    'static/resources/project_images/get_correlations.png',
                    'static/resources/project_images/data_insight_compare_country.png',
                ],
                'topics': ['Data Collection', 'Node.js', 'React', 'Python Libraries', 'Scripts', 'Google Cloud'],
            },
            {
                'fields': {
                    'title': 'Bookstore',
                    'year': 2021,
                    'technology': 'Spring, Java, Bootstrap, HTML, CSS, Javascript, MYSQL',
                    'class_event': 'Software Engineering Class',
                    'github_link': '',
                    'project_link': '',
                    'disclaimer': 'Project repository is not available publicly. Contact me for more information!',
                    'role': 'Frontend Developer Team Lead',
                    'description': 'For this project, we created a ecommerce bookstore website that allowed customers to purchase books and for admins to check inventory with a functional emailing system.  Our class taught us the agile development methodology and we made this project in increments while submitting deliverables.',
                    'experience': 'I designed the UI/UX, built the frontend and mentored my other frontend groupmate. Since I was the only one who knew how to work on the frontend, I took the role designing and implementing a lot of the frontend while mentoring my groupmate on how Bootstrap, CSS, HTML and JavaScript worked. I learned a lot more about Bootstrap during this stage and used more components like modals and carousels. I also learned how to use Thymeleaf while giving support to the backend when we were linking together the backend and frontend. I had tons of fun designing the frontend since this project required a lot of functioning components together with a lot of pages to work on.\n\nThis project gave me a taste of working with Spring framework. Since I knew about frameworks, I recommended my team to use a framework since I felt like we would all learn more and be better structured this way. Spring was difficult because of the learning curve but I was very proud of our team because we managed to pull it off and got complimented by the TA since we were the only team to use Spring.',
                    'reflection': 'This was one of the project\'s where I felt extremely proud of my team. We communicated well, did our work and even though we had to pull all-nighters to finish deliverables, we all were responsible for our own parts. I enjoyed mentoring and teaching my groupmate and we both did great implementing the frontend. Overall, I learned a lot about frontend in this project and also learned a lot about soft skills.',
                    'improvements': 'There was some bugs which was mainly little things in the backend. The frontend could use some more styling but I felt like it\'s pretty good as it is.',
                },
                'main_image': 'static/resources/project_images/home.png',
                'images': [
                    'static/resources/project_images/login.png',
                    'static/resources/project_images/registration.png',
                    'static/resources/project_images/activate_account.png',
                    'static/resources/project_images/activate_account_0F15Gtv.png',
                    'static/resources/project_images/browse.png',
                    'static/resources/project_images/product_info.png',
                    'static/resources/project_images/search_results.png',
                    'static/resources/project_images/search_error.png',
                    'static/resources/project_images/cart.png',
                    'static/resources/project_images/checkout.png',
                    'static/resources/project_images/order_confirm.png',
                    'static/resources/project_images/profile.png',
                    'static/resources/project_images/profile_2.png',
                    'static/resources/project_images/profile_update.png',
                    'static/resources/project_images/error_page.png',
                ],
                'topics': ['Spring', 'Tomcat', 'ThymeLeaf', 'Bootstrap', 'Agile Methodology'],
            },
            {
                'fields': {
                    'title': 'Price Engine',
                    'year': 2021,
                    'technology': 'Django, Python, Bootstrap, HTML, CSS, Javascript, Beautiful Soup, Google Cloud',
                    'class_event': 'UGA Hacks 6',
                    'github_link': 'https://github.com/fahimtran/ugahacks6',
                    'project_link': 'https://priceengine.online/',
                    'disclaimer': '',
                    'role': 'Frontend Developer',
                    'description': 'Our idea was to create a project that allowed users to search items which will then use an Beautiful Soup script to webscrape Google Shopping to pull up the best prices.',
                    'experience': 'For this project, I designed the UI/UX and implemented frontend while my teammate created the python script for the backend. This was one of the first projects that I tried to complete in an hackathon. This project went by in a daze since we tried to do it in a short period of time for UGA Hacks 6.',
                    'reflection': 'This project was eye opening because we attempted to complete it within a tight timeline where we only had 2 days to complete it since it was a hackathon. While our project was a good idea, we did not foresee the issue that Google did not allow other parties to web scrape their shopping data so in the end the project did not work out.',
                    'improvements': 'The main issue was we couldn\'t webscrape our information from the Google Shopping. If we figure out an alternative and then reimplement it to get it to pull up a list so that it would function then that would be an good first step. Then I could implement the frontend that goes with that part too.',
                },
                'main_image': 'static/resources/project_images/chrome_DNVxevr7Zd.png',
                'images': [],
                'topics': ['MVT Django', 'CSS tricks for background', 'Python Virtual Environment'],
            },
            {
                'fields': {
                    'title': 'Portfolio',
                    'year': 2021,
                    'technology': 'Django, Bootstrap, HTML, CSS, Javascript, SQLite, Google Cloud',
                    'class_event': 'Personal Project',
                    'github_link': 'https://github.com/ChinZhang/portfolio',
                    'project_link': 'http://chinzhang.com/',
                    'disclaimer': "- You're on it right now!",
                    'role': 'Full Stack Developer',
                    'description': "You're on here now! In the earlier days of 2021, I decided to embark on the journey of making my own portfolio. My visions had came a long way but my goal was to mainly make a website that introduced me, listed my job experiences and my projects.",
                    'experience': 'At the time when I started this project, I had limited knowledge about web development and was in the process of learning Django and Bootstrap. I had a vague idea of the UI/UX design that I wanted when I first began working on this project, but it progressed as I worked on building it. I built upon components that Bootstrap offered and styled them according to my tastes. I was going for a feel that represented me by using my own photography and by using a subtle but colorful light mode and dark mode so I could be more creative. \n\nThe backend was built using the Django framework and it used SQLite as the database. I decided to go with SQLite as my database since the data from my project was lightweight. I figured out a lot of the backend as I went since I didn\'t have that much knowledge in Django. It was the same for the other important features on my website such as the mailing for my contact me page and for the google ReCAPTCHA.',
                    'reflection': 'The hardest part of this project was to stay focused on my goals in creating this project because I had so many design ideas that I wanted to incorporate that was out of my skill level. As I progressed in learning more web development tools, I almost scratched this entire project because I also wanted to do something in React. In the end, I realized it is better to finish the basics in what I have, learn more tools, and then fully commit to making an even more responsive and complicated website. Overall, I learned a lot and I\'m glad that I was able to complete this project.',
                    'improvements': 'The main component that is missing in this project to me is for it to be more interactive. I had early ideas of an interactive landing page to interest visitors where they could interact with my page but that proved to be too time consuming for me to focus on. Another idea is for the project section to interest the user more by providing sample images before they click on the button to pull up the modal so they would know what the project is about. I also think I can improve my color selections and add some other UX features.',
                },
                'main_image': 'static/resources/project_images/chrome_TatK7nnOq1.png',
                'images': [
                    'static/resources/project_images/chrome_M02pWhHMbN.jpg',
                ],
                'topics': ['Responsiveness', 'Mailing - SendGrid', 'Google Recaptcha', 'Light and Dark Mode', 'Django Models', 'Crispy Forms'],
            },
        ]

        for proj_data in projects:
            fields = proj_data['fields']
            obj, created = Project.objects.get_or_create(
                title=fields['title'],
                defaults=fields,
            )
            if created:
                self.stdout.write(self.style.SUCCESS(
                    f'  Created project: {obj.title}'
                ))
            else:
                self.stdout.write(f'  Project already exists: {obj.title}')

            # Set main image if not already set
            if not obj.image and 'main_image' in proj_data:
                obj.image = proj_data['main_image']
                obj.save()
                self.stdout.write(self.style.SUCCESS(
                    f'    Set main image: {proj_data["main_image"]}'
                ))

            # Create topics for this project
            for topic in proj_data['topics']:
                topic_obj, topic_created = TopicsLearnedList.objects.get_or_create(
                    project=obj,
                    topics=topic,
                )
                if topic_created:
                    self.stdout.write(self.style.SUCCESS(
                        f'    Created topic: {topic}'
                    ))
                else:
                    self.stdout.write(f'    Topic already exists: {topic}')

            # Create additional images
            for img_path in proj_data.get('images', []):
                img_obj, img_created = ProjectImage.objects.get_or_create(
                    project=obj,
                    images=img_path,
                )
                if img_created:
                    self.stdout.write(self.style.SUCCESS(
                        f'    Created image: {img_path}'
                    ))
                else:
                    self.stdout.write(f'    Image already exists: {img_path}')
