# AI Voice Command Analyzer
# logic question one 
def analyze_command(command) :
    if command == "lights on" :
        return "turning on lights"
    elif command ==  "lights off" :
        return "turning off lights" 
    elif command ==  "play music" :
        return "playing music"
    else :
        return "unknown command"
analysis = analyze_command("lights off")
print(analysis)

# Smart Digital Photo Organizer
# logic question 2 
def organize_phtos(photos) :

    count = 0 
    for beach in photos : 
        if "beach" in beach :
            print(beach)
            count = count + 1
    return count
photos = ["beach.jpg", "birthday.png", "beach2.jpg", "family.png", "beach3.jpg"]
beach_count = organize_phtos(photos) 
print(beach_count , "beacch photos found")
    