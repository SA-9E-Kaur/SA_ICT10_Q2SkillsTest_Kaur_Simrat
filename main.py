from pyscript import document, display

# dictionary of club info
club_info = {
    "chess": {
        "name": "Chess Club",
        "description": "A group for students who enjoy playing and learning chess.",
        "meeting_time": "Wednesdays | 3:30 - 5:00 PM",
        "location": "Room 405",
        "advisor": "Mr. Santos",
        "members": 20,
        "category": "Academic"
    },

    "drama": {
        "name": "Drama Club",
        "description": "For students who love acting, theatre production, and performing.",
        "meeting_time": "Mon & Thu | 4:00 - 6:00 PM",
        "location": "MM Hall",
        "advisor": "Ms. Evangelista",
        "members": 22,
        "category": "Arts"
    },

    "robotics": {
        "name": "Robotics Club",
        "description": "Build, design, and program robots for school competitions.",
        "meeting_time": "Tuesdays | 3:45 - 5:30 PM",
        "location": "Computer Lab",
        "advisor": "Ms. Pasco",
        "members": 18,
        "category": "Academic"
    },

    "debate": {
        "name": "Debate Club",
        "description": "A club that practices public speaking, arguments, and critical thinking.",
        "meeting_time": "Fridays | 3:30 - 5:00 PM",
        "location": "Room 507",
        "advisor": "Ms. Carabot",
        "members": 12,
        "category": "Academic"
    },

    "art": {
        "name": "Art Club",
        "description": "A creative space for students who want to explore drawing and painting.",
        "meeting_time": "Wednesdays | 3:45 - 5:15 PM",
        "location": "Art Room",
        "advisor": "Mr. Balajadia",
        "members": 20,
        "category": "Arts"
    }
}

# function to display club info
def show_club_info(event):
    club_id = document.getElementById("club-select").value
    info_box = document.getElementById("club-info")

    # if no club selected
    if club_id == "":
        info_box.innerHTML = "Please select a club first."
        return
    
    data = club_info[club_id]

    output = (
        f"Club Name: {data['name']}\n\n"
        f"Description: {data['description']}\n"
        f"Meeting Time: {data['meeting_time']}\n"
        f"Location: {data['location']}\n"
        f"Advisor: {data['advisor']}\n"
        f"Number of Members: {data['members']}\n"
        f"Category: {data['category']}"
    )

    display(output, target="club-info", append=False)
