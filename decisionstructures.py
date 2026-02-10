#given information
speedlimit = float(input('What is the speed limit?:'))
speed = float(input('What is the speed you are travelling at?:'))
distance = float(input('How many miles are you travelling?:'))

#calculate amount of time
time = distance/speedlimit
speedtime = distance/speed

minsperhour = 60
speedtimemin = speedtime*minsperhour
timemin = time*minsperhour
timesaved = timemin - speedtimemin

#display to user
if speed > speedlimit:
    print(f'It takes {timemin:.2f} minutes to travel {distance:.2f} miles while going the speed limit.')
    print(f'It takes {speedtimemin:.2f} minutes to travel {distance:.2f} miles while speeding.')
    print(f'You are saving {timesaved:.2f} minutes.')

else:
    print('You are driving safely but not saving time.')
