# Pigeon Connect
![Logo](./logo.png)

*Last updated: November 5, 2026*

**Team Members:**
- Peter Brumbach
- John Bauer
- Ella Kocher
- Alissa Hoover
- Lucas Sanderson

## Introduction

Pigeon Connect is a school communication application being developed for our client, Central Christian Academy in Houston, PA, to replace the school's current app. The purpose of this project is to streamline communication among teachers, parents, and administrators and to keep student information, particularly transportation arrangements, accurate and accessible to everyone who needs it. The target users are the teachers and parents associated with the school, along with the administrators and other faculty who send school-wide announcements and manage student records. Because student information changes frequently, the application is designed so that it can be updated as needed.

The main features of Pigeon Connect support communication and transportation management. 
> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> fix above - not a sentence 

Teachers and parents can exchange direct messages, and teachers and administrators can send announcements to a single class or to the entire school. Parents choose how they receive these notifications: through the app, by email, or in a printable form. For transportation, parents can update their child's transportation type when plans change, and teachers and administrators must approve each change before it appears on the transportation dashboard that teachers use at the end of the school day.

## Representative Tasks

Pigeon Connect is intended to functionally replace the school's current communication app, so the representative tasks below reflect the functions the school currently uses and needs. Each task describes a realistic goal for one of the application's target users: administrators, teachers, or parents. Tasks marked **MVP** are the ones the team currently expects to support in the minimum viable product. This designation is tentative and may change as the project scope is refined.

- **MVP:** Admins can view all students in the school.
    - Lisa is an admin at the school. She receives a call from Jill's parents. They do not know whether they have an account in Pigeon Connect, so they ask Lisa to check for them. After logging on, she can see every account affiliated with the school. She locates Jill's account and confirms to the parents that Jill is in the system.

> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> I dont understand the need for this -- do they need an account that is created by the admins before downloading the app???  if so - i would prefer this to be automated rather than having a call --- they download the app (maybe on a new phone) - enter identifying info --- and if they have an account already  it might just do a 2-factor to make sure this a valid login, and if they dont have an account a request is sent to to the admin who can check details and confirm (perhaps need a phone call still here depending on the identifying info of the request - but the above seems like an outdated workflow)  

- **MVP:** Teachers can view all students in their classes.
    - Mark, a science teacher, is trying to learn the names of all the students in his classes. Although he is usually great at remembering names, a few students from his chemistry class keep slipping his mind. He logs into Pigeon Connect, locates his chemistry class, and finds the names of the three students he forgot.

- **MVP:** Admins can contact everyone associated with the school.
    - Lisa is an admin at the school. She learns that the date of the upcoming Christmas concert has changed. She creates a notification and sends it to all the parents, teachers, and other admins so that the students will be ready on the correct date.

- **MVP:** Teachers can contact the parents of all the students in one of their classes.
    - As a science teacher, Mark enjoys giving his students fun experiments to do in class. Sometimes these experiments require students to bring in something from home. Mark wants to do an experiment involving paper towel rolls on Friday. It is currently Monday, and he wants to notify the parents so that their children have paper towel rolls in time. Mark creates a notification for his third-period science class that is sent to the parents of that class only, not to the parents of all his science classes.

- **MVP:** Teachers can contact the parents of a particular student in a one-on-one conversation.
    - Amanda Bright has been struggling in her sixth-grade math class. Her teacher, Ms. Roller, wants to meet with Amanda's parents to discuss options for supporting her better. Ms. Roller messages only Amanda's parents so that they can talk through the options.
> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> I think perhaps this should not be mvp - announcements and notifications are a different animal than in-app chat


- **MVP:** Parents can receive communications from the school through the app, by email, or in printed form.
    - Mary and John prefer to have physical records of important information so that they can pin it to the cork board in their kitchen. When they began using the new app for their son's school, they noticed that they could receive notifications from the school in the app, by email, or in a printable form. Now, every time their son's teacher communicates important information about upcoming dates and events, Mary and John easily print the notification and pin it next to their calendar in the kitchen.
> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> maybe not mvp?


- **MVP:** Parents can contact the school to communicate a change of transportation for their child.
    - Holly's father has an emergency that requires him to travel out of town for a meeting, so he will not be home in the evening when Holly gets off her bus. He has asked Holly's grandparents to watch her for the next few days. To communicate this change, Holly's father contacts the school through the app to say that his daughter will be picked up by her grandparents instead of taking the bus home.

> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> I think include that he checks back later and sees that it was viewed by admin and successfully communicated and changed????

- **MVP:** Teachers can see the transportation status of their students on the dashboard of the app.
    - It is the end of the school day, and students are getting ready to leave. Mr. Smith, the homeroom teacher for the tenth-grade class, needs to separate the students into groups for pickup, bus, and after-school programs. Through the app, he sees the transportation status of each of his homeroom students on his dashboard. He notices that Holly was changed from bus line to parent pickup, so he can make sure she is in the correct group and does not accidentally get on the bus home.
> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> Even though this is in the next one, i think you should add that they ack this somehow -- still leave the next task


- **MVP:** Two approvals by teachers or admins must be made before a student's end-of-day transportation status is updated on the dashboard.
    - When Holly's father notifies the school that Holly will be parent pickup and not on the bus, Lisa, the admin who received the phone call, creates a transportation status change request and enters one approval for it. Mr. Smith, Holly's end-of-day homeroom teacher, sees the change request and gives the second approval. Holly's transportation status on the dashboard is then officially changed from bus line to parent pickup for the day.

- **MVP:** At the end of the school year, the app's database is archived and cleared, keeping only the necessary and recurring information, to make room for the next school year's student database.
    - The school year is over, and administration is already preparing for the next one. Steve, the school's IT expert, is in charge of the system database. He archives all of the records from this school year and clears the database so that, when next year's student database is uploaded, the parents of the fifth-grade class will not still receive notifications meant for the fourth-grade class. Steve also ensures that the contact information of new students' parents is uploaded into the system, while the parents of graduates are no longer in the system after the archive and clearing process.

> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> good task but not mvp?  can be done manually if necessary

- Teachers can schedule events for their class.
    - Mr. Allen, an eighth-grade science teacher, wants to take his students on a field trip to the Carnegie Science Center. Using the app, he creates an event entry that is visible to all the parents in the class.

- Admins can schedule events for the school.
    - Lisa, an admin for the school, wants to alert all parents about the Fall Ball coming up in a month. Using the app, she creates an event entry so that parents know when the Fall Ball is happening.

- All users can view their respective calendars.
    - Dave is the parent of an eighth-grade student and a high school junior. He wants to know whether any upcoming events require his attention. After logging onto the app, he views his calendar, which displays a field trip for his eighth grader and a dance for his high school junior.

> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> I think maybe missing one mvp task --- when parents log on the first time - do they provide any info like childrens names and childrens teacher??? or do admins do all of this manually --- seems like it could save admins time if this is something parents know --- but this is optional --- do what the school wants but if there is info at first login or optional info that can be added later - include here and the effects of adding info 

## Related Work

This section compares Pigeon Connect with four existing products that offer similar communication or transportation features: ClassDojo [1], Pikmykid [2], School Dismissal Manager [3], and Seesaw [4]. Each comparison identifies what our application will share with the product, where it will differ, and what our team learned from the comparison.

### ClassDojo

ClassDojo is a website and application that allows communication between teachers and students [1]. It includes the ability for teachers to add calendar events and send images that parents can view and interact with [1]. ClassDojo contains some elements that will not be included in our school communication application. An example is an option for students to gain points for behavior, which is also viewable by parents [1]. Our application will not have that feature but will contain more options for communication between school staff and parents about changing and viewing transportation updates. It will also give parents more options for how they receive updates, such as through text or email.

Our client already uses ClassDojo as an optional resource for parents to communicate with teachers. Our application would replace the communication aspects of ClassDojo, making them better suited to the school's needs, specifically by including office staff in transportation communication and in sending information to parents. ClassDojo has a very clean and inviting interface [1]. It is free but has a "Plus" version that costs money [1]. Our application may be able to add some of these costly features for free. One example is that our application will show whether a transportation change from a parent has been reviewed. ClassDojo requires the paid "Plus" subscription to see whether a teacher has viewed a message [1]. Our application will add free features that match the school's specific needs (ClassDojo).

### Pikmykid

Pikmykid is a website that focuses on school safety [2]. It provides student hall passes, tools to help transportation run smoothly, emergency reunification systems, and more [2]. Our school communication application relates to Pikmykid in the way it handles changing student transportation needs. Pikmykid provides a way for parents to make same-day or future changes to how their child gets home, such as being picked up by a parent or riding the bus [2]. Our application will do the same, and it will also have other communication functions.

Pikmykid has some features that may be useful future additions to our application as we spend more time collecting information from current teachers at Central Christian Academy. Examples are making sure students are released to the correct adult and providing a way for parents to check in when they arrive to pick up their child [2]. These features are not the focus of our application but may be discussed as future additions. Parents can download the Pikmykid application for free, but it is not free for schools to use. Purchasing it would help solve Central Christian Academy's transportation issues, but the school would be paying for more tools than it may need. We will be able to provide the exact features the school wants for free (Pikmykid).

### School Dismissal Manager

School Dismissal Manager is an application made to address issues specific to student transportation in schools [3]. It allows parents to use an application on their phone to make updates about their child's transportation needs [3]. It also provides a system to handle lines of cars waiting to pick up students [3]. It provides some of the same features our school communication application will provide, such as updating teachers on student transportation changes through the application and sending app notifications to parents [3].

One major difference is in how teachers are notified of changes. In School Dismissal Manager, teachers are notified of all student transportation changes only at the end of the day [3]. In our application, changes will need approval from the teacher and/or office administrators (admins), and the teacher will be notified when the request arrives rather than all at once at the end of the day. School Dismissal Manager has an outdated interface and does not let parents use it through a website; it must be installed on their phones [3]. It does let an admin set a time after which parents can no longer make changes, which would be a useful feature for our application [3].

School Dismissal Manager is not free to use, and it does not offer communication between parents and teachers that is unrelated to dismissal [3]. Central Christian Academy would need to purchase this application as well as a communication application to meet all of its needs. This could make communication harder and more confusing, because more staff and parents would need multiple apps or websites to communicate clearly. Our school communication application will fulfill both needs for the school for free (SchoolDismissalManager).

### Seesaw

Seesaw is an application and website that provides many resources for schools, focused on helping students learn [4]. It provides teacher-led AI, learning activities and tools for students, communication tools for parents and teachers, and more [4]. Our school communication application will not contain all of these features but will focus on the same kinds of communication tools. Seesaw allows teachers to send reminders that parents can interact with, as well as back-and-forth messaging between a parent and a teacher [4].

Seesaw also provides analytics on student performance [4]. While our application is not focused on student performance, it may include a similar feature for viewing analytics on parent communication changes throughout the year. Seesaw also allows messages to be translated into different languages, which makes communication clearer and more inclusive and may be a beneficial feature for our application [4]. Seesaw is free but has premium features that teachers can purchase. While Seesaw provides many more tools than our application, its communication features are very similar to those we will include, alongside our transportation communication tool (Seesaw).

### Fine-tuning UI

Some of our biggest priorities when it comes to UI are the readability of pages, user's ability to understand where they are on the application, and reducing cognitive load. 

Apple UI notes:
Apple, the popular seller of SmartPhones and other technology, on their main website [5] have a good UI strategy involving the perceived transition between pages that we would like to take note of for our transitions. Whenever you click on a page of the navigation bar, the page below goes blank for a moment, and then the title of the page appears, followed by a a line of small clickable images below it. This can be seen with Figure 1 as the large "iPhone" title starts out as transparent and then is solid by Figure 2, also different clickable iPhone options consecutively appear one after another.

We don't have to necessarily worry about the exact extent of how novel our text transitions are, but say even for something like the announcements page the title "announcements" appearing first, and then different announcements afterword, could help with comprehension of the page.

It's also admirable how how in Figure 2 you can see the "iPhone" title is bold, big, and given plenty of space. You have to scroll down if you want to get more info than what is currently given. For our pages, uncluttering the space aroudn the title of our pages could help with comprehensability of where the user currently is. It's worthy to note that in Figure 2 the "iPhone" word on the nav bar isn't even highlighted, but it's still pretty clear where you are.

It's also good to note that if you click on the same nav bar on the item as the page you already are on, the transition just happens again (page below nav abr goes blank for a second), we could defintiely borrow from this so users have a way of making sure they know what page they are on.

Vercel UI notes:
Vercel is a developer infrastructure and a cloud infrastructure company that has it's own customer website [6]. As seen in Figure 3, "Products" in the nav bar has its own special drop down menu that appears when hovering a cursor over it. For our application we may not want to have this option for every nav bar item on every page, but for say a teacher user, if they want to make an announcement while on another page, they may benefit from something like hovering their cursor over "announcements" and then clicking a "make an announcement" option instead of going to the full page and then finding that option.

![alt text](image.png)
Figure 1: Apple.com iPhone page as the transition starts

![alt text](image-1.png)
Figure 2: Apple.com iPhone page after the transition finishes

![alt text](image-2.png)
Figure 3: Drop down menu for "Products" in the nav bar, displayed on each page (in this image from the homepage)

> [!IMPORTANT]
> **INSTRUCTOR COMMENT — ACTION REQUIRED**
>
> Please add numbered in-text citations (e.g., [1], [2]) throughout your Related Work section and use the corresponding numbers in your bibliography. Readers should be able to identify which sources support your claims.

## Results from User Testing of UI Version 1.0

### Testing Procedure
The testing procedure started with some tasks to have users complete throughout the app. Some testers spent more time exploring the app on their own while others followed the list of tasks more closely.

The tasks gave the users a specific role to follow in the web app as htey figured out how to perform a certain task this role should be able to complete.

The tasks include:
- You are a parent. Try submitting a transportation change request. You need to change your child’s transportation (Liam Thompson) to Parent Pick-up. 

- You are a parent. Try changing your contact preferences from being in the app to email instead. Now sign out. 

- You are a teacher. Try messaging the parents of a student (Emma Johnson) who is in your 6th Grade Science Class. 

- You are a teacher. Try accepting the transportation request you got for a student (Noah Patel) who is switching from Walking Home to Parent Pick-up. Now sign out. 

- You are an administrator. Try creating and sending an announcement that will only be sent to Grades 1st, 2nd, and 3rd. 

After each task, a user was presented with questions to help the developers better understand what they were experiencing.

The questions include:
- What was confusing or difficult?
- What would you improve?

### Participants

10 people tested the Pigeon Connect web app. The testers included a wide range of ages where some had more experienced with navigating apps than others. Multiple teachers, who are one of the main intended users of this app, participated in UI testing. One of these teachers works at Central Christian Academy which is who the app is being built for. Another testers was the office manager of Central Christian Academy and would be using this app daily as an admin role.

### Results
| Feature | Difficulties/Observations |
|----------|----------|
|  Navigation   |   Users struggled to notice the navigation bar as the main way to switch between screens. They also struggled to see that a new page appeared when they clicked a tab on the navigation bar.  |
|  Send/Create New Announcement   |  Users expected to see a "Create New Announcement" button on the current announcements screen instead of a tab in the navigation bar.  |
|  Contact Preferences  | Users expected to find the contact preference options by clicking on the profile icon. Instead, it had to be accessed by navigating through other screens.  |
|  Visual Design |  Users felt that more color needed to be included throughout the app for greater visual distinction. |
| Customized Class Cards| Users suggested the ability to be able to customize a class card as a teacher to make them more visually distinct and facilitate visual grouping.|
| Filtering | Many users emphasized the need for filtering options throughout the app.|
|Clutter| Users felt that some areas had a lot of dead space and other areas had too many wordy descriptions.|
|Announcement Cards| Users suggested that the dates on an announcement card are the date of the event rather than the date it was posted. Also, they suggested removing the summary so that users will actually take the time to click on the announcement and read all the details instead of just skimming past it. |


All testers completed the assigned tasks with little to no assistance. They also reported that the app was easy to use once they became familiar with its navigation and adjusted to the unexpected placement of certain buttons.


## Improvements from UI Version 1.0 to Version 2.0


### Improvement #1
#### Before
![Initial classes view](initial-classes-view.png)

#### After
![Improved classes view](improved-classes-view.png)

In user testing, many people didn't know which page they were on, and they often clicked the nav bar link for the page they were already viewing. We also received feedback that teachers would prefer using colors to sort their classes instead of seeing a plain white view for all of them.

We solved the navigation problem by darkening the nav bar and highlighting the current page. This separates the nav bar from the rest of the page and makes it clear where you are. For teachers, we also made the Classes page the first page they see after logging in. Previously, they landed on Announcements.

We solved the classes problem by letting teachers assign a color to each class, as shown in the "after" photo. This makes classes easier to identify and lets teachers customize their page. Additionallly, we created filters for the classes. This allows teachers to 'unclutter' their view if they have too many classes and they need to find a specific one.


### Improvement #2

#### Before
![Initial announcements page](initial-announcements-page.png)

#### After
![Improved annoucements page](improved-announcements-page.png)

In user testing, many people couldn't find where to send announcements because that option was in the nav bar, which wasn't very clear. Users were also confused by the dates on announcements, which showed when the post was made rather than the date of the event it described. In addition, the summaries on the announcement cards discouraged users from clicking through to read the full announcement.

We fixed the announcement creation problem by adding a clear, dark button with a plus sign that prompts users to send an announcement. The option now lives on the Announcements page instead of in the nav bar, which is where users expect to find it.

We fixed the card problems by replacing the post dates with the dates of the associated events. We also removed the summaries so users click into each announcement to see the full details.


## Bibliography

[1] ClassDojo. "ClassDojo Plus." ClassDojo, https://www.classdojo.com/plus/. Accessed 20 Sept. 2026.

[2] Pikmykid. "Dismissal Management." Pikmykid, https://www.pikmykid.com/solutions/dismissal-management. Accessed 20 Sept. 2026.

[3] SchoolDismissalManager. "How It Works." SchoolDismissalManager, https://www.schooldismissalmanager.com/HowItWorks.aspx. Accessed 20 Sept. 2026.

[4] Seesaw. "Seesaw." Seesaw, https://seesaw.com/. Accessed 20 Sept. 2026.

[5] Apple. "Apple." https://www.apple.com/. Accessed 5 Dec. 2026.

[6] Vercel. Vercel. https://vercel.com/home. Accessed 5 Dec. 2026.
