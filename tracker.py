# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#the point of this program is to make a tracker that tracks habits and sucess of new year's resolutions. 

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY

# Level 1 Plan

# The program should result in the amount of days that a check in was done for a specific habit/resolution
# Step 1: go through each check in one at a time 
# Step 2: only keep the first check-ins where the resolution is the one that we are targeting/looking for (we file it out using the set() function)
# Step 3: make sure I do not count any multiples
# Comes out: the number of different days that a resolution was done

#little note that check ins is the list of many things that were done and were trying to classify 
#them into the right places so that the organization is better


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    day = set()
    for numDay, whatYouDid in checkins:
        if whatYouDid == resolution:
            day.add(numDay)
    return len(day)

# Set up Plan:
# Step 1: collect the different days for this resoltuion
# Step 2: put the days from earliest to latest ( we do this with the function sorted() )
# Step 3: go through the days one at a time
# Step 4: if the day is right after the last one, add one to the streak
# Step 5: if it isn't, then start the streak over at 1 
# Step 6: if the streak so far is bigger than any other previous streak, then replace the previous longest streak with this one
# Step 7: remember this day as the previous day before moving on (this was the hardest part finding out what timedelta was and using it within the code ) 
# Comes Out: both the longest and current streak. 
# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    day = set()
    for numDay, whatYouDid in checkins:
        if whatYouDid == resolution:
           day.add(date.fromisoformat(numDay))
    in_order = sorted(day)
    longest = 0
    current = 0
    previous_day = None
    for one_at_a_time in in_order:
        if previous_day is not None and one_at_a_time == previous_day + timedelta(days=1):
            current +=1 
        else:
            current =1
        if current > longest:
            longest = current
        previous_day = one_at_a_time
    today = date.fromisoformat(today)
    if previous_day != today and previous_day != today - timedelta(days=1):
        current = 0
    return longest, current

# Set up Plan: 
# Step 1: collect the days as real dates
# Step 2: if there are no check ins return streak to 0 
# Step 3: start at the first check in and go until today
# Step 4: if they check in that day, increase the streak and if necessary increase the longest 
# Step 5: if they missed it and it's today, do nothing because the day isn't over
# Step 6: if they missed it and this months freeze is unsued, save the streak but do not increase
# Step 7: if they missed it and the freeze is already used, make the streak 0 
# Step 8: if the streak is bigger than the longest, save it as the new longest streak
# Comes out: the longest streak and the current streak 
# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    day = set()
    for numDay, whatYouDid in checkins:
        if whatYouDid == resolution:
           day.add(date.fromisoformat(numDay))
    today = date.fromisoformat(today)
    if len(day) == 0:
        return 0,0
    longest = 0
    current = 0 
    freeze_month = None
    this_day = min(day)
    while this_day <= today:
        month = (this_day.year, this_day.month)
        if this_day in day:
            current += 1
        elif this_day == today:
            pass
        elif month!= freeze_month:
            freeze_month = month
        else:
            current = 0
        if current > longest:
            longest = current
        this_day = this_day + timedelta(days=1)
    return longest, current


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
