from django.shortcuts import render

# Home page
def home(request):
    return render(request, 'core/home.html')


# Teams page
def teams(request):   
    teams = [
        {"name": "Mumbai Indians", "trophy": 5},
        {"name": "Chennai Super Kings", "trophy": 5},
        {"name": "Kolkata Knight Riders", "trophy": 3},
        {"name": "Rajasthan Royals", "trophy": 1},
        {"name": "Royal Challengers Bangalore", "trophy": 1},
        {"name": "Delhi Capitals", "trophy": 0},
        {"name": "Sunrisers Hyderabad", "trophy": 1},
        {"name": "Gujarat Titans", "trophy": 1},
        {"name": "Punjab Kings", "trophy": 0},
        {"name": "Lucknow Super Giants", "trophy": 0},
    ]
    return render(request, "core/teams.html", {"teams": teams})


# Captains page
def captains(request):
    captains = [
        {"team": "Mumbai Indians", "captain": "Rohit Sharma"},
        {"team": "Chennai Super Kings", "captain": "MS Dhoni"},
        {"team": "Kolkata Knight Riders", "captain": "Gautam Gambhir"},
        {"team": "Rajasthan Royals", "captain": "Sanju Samson"},
        {"team": "Royal Challengers Bangalore", "captain": "Virat Kohli"},
        {"team": "Delhi Capitals", "captain": "Rishabh Pant"},
        {"team": "Sunrisers Hyderabad", "captain": "David Warner"},
        {"team": "Gujarat Titans", "captain": "Hardik Pandya"},
        {"team": "Punjab Kings", "captain": "Shreyas Iyer"},
        {"team": "Lucknow Super Giants", "captain": "KL Rahul"},
    ]
    return render(request, "core/captains.html", {"captains": captains})


# Venue page
def venue(request):
    venue = [
        {"team": "Mumbai Indians", "venue": "Wankhede Stadium"},
        {"team": "Chennai Super Kings", "venue": "M. A. Chidambaram Stadium"},
        {"team": "Kolkata Knight Riders", "venue": "Eden Gardens"},
        {"team": "Rajasthan Royals", "venue": "Sawai Mansingh Stadium"},
        {"team": "Royal Challengers Bangalore", "venue": "M.Chinnaswamy Stadium"},
        {"team": "Delhi Capitals", "venue": "Arun Jaitley Stadium"},
        {"team": "Sunrisers Hyderabad", "venue": "Rajiv Gandhi International Stadium"},
        {"team": "Gujarat Titans", "venue": "Narendra Modi Stadium"},
        {"team": "Punjab Kings", "venue": "Himachal Pradesh Cricket Association Stadium"},
        {"team": "Lucknow Super Giants", "venue": "Bharat Ratna Shri Atal Bihari Vajpayee Stadium"},
    ]
    return render(request, "core/venue.html", {"venue": venue})


# Owner page
def owner(request):
    owner = [
        {"team": "Mumbai Indians", "owner": "Indiawin Sports Pvt Ltd"},
        {"team": "Chennai Super Kings", "owner": "Chennai Super Kings Limited"},
        {"team": "Kolkata Knight Riders", "owner": "Economic Times Group"},
        {"team": "Rajasthan Royals", "owner": "Rajasthan Royals Private Limited"},
        {"team": "Royal Challengers Bangalore", "owner": "United Sports Group"},
        {"team": "Delhi Capitals", "owner": "Capitals Sports and Media Private Limited"},
        {"team": "Sunrisers Hyderabad", "owner": "Sahara India Pariwar"},
        {"team": "Gujarat Titans", "owner": "Gujarat Titans Private Limited"},
        {"team": "Punjab Kings", "owner": "Punjab Kings Private Limited"},
        {"team": "Lucknow Super Giants", "owner": "Lucknow Super Giants Private Limited"},
    ]
    return render(request, 'core/owner.html', {'owners': owner})


# Stats page
def stats(request):
    teams = [
        {
            "name": "Chennai Super Kings",
            "matches": 238,
            "wins": 138,
            "losses": 96,
            "titles": 5,
        },
        {
            "name": "Mumbai Indians",
            "matches": 247,
            "wins": 139,
            "losses": 104,
            "titles": 5,
        },
        {
            "name": "Kolkata Knight Riders",
            "matches": 252,
            "wins": 128,
            "losses": 120,
            "titles": 2,
        },
        {
            "name": "Rajasthan Royals",
            "matches": 222,
            "wins": 110,
            "losses": 108,
            "titles": 1,
        },
        {
            "name": "Sunrisers Hyderabad",
            "matches": 182,
            "wins": 87,
            "losses": 91,
            "titles": 1,
        },
        {
            "name": "Royal Challengers Bangalore",
            "matches": 256,
            "wins": 123,
            "losses": 129,
            "titles": 0,
        },
        {
            "name": "Delhi Capitals",
            "matches": 238,
            "wins": 112,
            "losses": 121,
            "titles": 0,
        },
        {
            "name": "Punjab Kings",
            "matches": 232,
            "wins": 109,
            "losses": 119,
            "titles": 0,
        },
        {
            "name": "Gujarat Titans",
            "matches": 45,
            "wins": 28,
            "losses": 17,
            "titles": 1,
        },
        {
            "name": "Lucknow Super Giants",
            "matches": 44,
            "wins": 24,
            "losses": 20,
            "titles": 0,
        },
    ]

    return render(request, "core/stats.html", {"teams": teams})
 