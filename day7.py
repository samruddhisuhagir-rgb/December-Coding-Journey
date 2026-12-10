details = ("CandayHouse", "5:00pm", "Room2")
attendees_day1 = {"Sia", "Krish", "Tina"}
attendees_day2 = {"Meh", "Sia", "Grace", "Tina"}
workshop, time, room = details

print("Workshop's name: ", workshop, "Time: ", time, "Room: ", room)
print("Everyone: ", attendees_day1 | attendees_day2)
print("Who attended both: ", attendees_day1 & attendees_day2)
print("Total unique attendees: ", len(attendees_day1 | attendees_day2))