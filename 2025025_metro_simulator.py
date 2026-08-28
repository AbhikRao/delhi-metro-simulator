import time
"""Convert 'HH:MM' (24-hour) to minutes since midnight."""
def hhmm_to_minutes(hhmm):
    parts = hhmm.split(':')
    hours = int(parts[0])
    minutes = int(parts[1])
    return hours * 60 + minutes

"""Convert minutes since midnight to 'HH:MM' (24-hour), zero-padded."""
def minutes_to_hhmm(m):
    m = int(m) % (24*60)
    hours = m // 60
    minutes = m % 60
    if hours < 10:
        hh = "0" + str(hours)
    else:
        hh = str(hours)
    if minutes < 10:
        mm = "0" + str(minutes)
    else:
        mm = str(minutes)
    return hh + ":" + mm

"""Return the frequency of metro corresponding to the time of day"""
def get_frequency_at(minute_of_day):
    if (480 <= minute_of_day <= 599) or (1020 <= minute_of_day <= 1139):
        return 4
    return 8

"""Data Loading"""
with open("Metro_data.txt", 'r', encoding='utf-8') as metro_data:
    Blue1_stations = []
    Blue2_stations = []
    Magenta_line_stations = []
    Blue1_times = []
    Blue2_times = []
    Magenta_times = []
    Interchange = []
    for lines in metro_data:
        line = lines.strip()
        parts = [p.strip() for p in line.split(',')]
        count_number, line_name, station, next_station, travel_time, interchange = parts
        count_number = int(count_number)
        travel_time = int(travel_time)
        if count_number <= 49:
            Blue1_stations.append(station)
            Blue1_times.append(travel_time)
            if count_number == 49:
                Blue1_stations.append(next_station)
        elif 49 < count_number <= 56:
            Blue2_stations.append(station)
            Blue2_times.append(travel_time)
            if count_number == 56:
                Blue2_stations.append(next_station)
        elif 56 < count_number <= 80:     
            Magenta_line_stations.append(station)
            Magenta_times.append(travel_time)
            if count_number == 80:
                Magenta_line_stations.append(next_station) 
        interchange = interchange.strip()
        if interchange.lower() == "yes":
            Interchange.append(station) 
            Interchange = list(dict.fromkeys(Interchange))

"""Calculates the time of given station from start and end of the line."""
def time_calculator(station_name, line):
    if line == "Blue line 1":
        total_time = sum(Blue1_times)
        station_index = Blue1_stations.index(station_name)
        time_list_till_station = Blue1_times[:station_index]
        time_taken_till_station = sum(time_list_till_station)
        time_other_side = total_time - time_taken_till_station
    elif line == "Blue line 2":
        total_time = sum(Blue2_times)
        station_index = Blue2_stations.index(station_name)
        time_list_till_station = Blue2_times[:station_index]
        time_taken_till_station = sum(time_list_till_station)
        time_other_side = total_time - time_taken_till_station
    else: 
        total_time = sum(Magenta_times)
        station_index = Magenta_line_stations.index(station_name)
        time_list_till_station = Magenta_times[:station_index]
        time_taken_till_station = sum(time_list_till_station)
        time_other_side = total_time - time_taken_till_station
    return time_taken_till_station, time_other_side

"""Creates two lists of all the times when metro arrives on a station from both the sides(start and end of line)"""
def list_of_all_possible_times(time_taken_till_station, time_other_side):
    times = [360 + time_taken_till_station]
    for i in range(15):
       element_in_list= times[-1]
       element_in_list=element_in_list+ 8
       times.append(element_in_list)
    for i in range(30):
       element_in_list= times[-1]
       element_in_list=element_in_list+ 4
       times.append(element_in_list)
    for i in range(53):
       element_in_list= times[-1]
       element_in_list=element_in_list+ 8
       times.append(element_in_list)
    for i in range(29):
       element_in_list= times[-1]
       element_in_list=element_in_list+ 4
       times.append(element_in_list)
    for i in range(29):
       element_in_list= times[-1]
       element_in_list=element_in_list+ 8
       times.append(element_in_list)
    
    rev_times = [360 + time_other_side]
    for i in range(15):
       element_in_list= rev_times[-1]
       element_in_list=element_in_list+ 8
       rev_times.append(element_in_list)
    for i in range(30):
       element_in_list= rev_times[-1]
       element_in_list=element_in_list+ 4
       rev_times.append(element_in_list)
    for i in range(53):
       element_in_list= rev_times[-1]
       element_in_list=element_in_list+ 8
       rev_times.append(element_in_list)
    for i in range(29):
       element_in_list= rev_times[-1]
       element_in_list=element_in_list+ 4
       rev_times.append(element_in_list)
    for i in range(29):
       element_in_list= rev_times[-1]
       element_in_list=element_in_list+ 8
       rev_times.append(element_in_list)

    return times, rev_times

"""Return the desired output for Metro Timing Calculator(Question 1)"""
def shortest(times, rev_times, current_time, line):
    time1 = "###$$$$$"
    index1 = 0
    for t in times:
        if current_time <= t:
            time1 = t
            index1 = times.index(t)
            break  

    time2 = "@@###"
    index2 = 0
    for j in rev_times:
        if current_time <= j:
            time2 = j
            index2 = rev_times.index(j)
            break
    if line == "Blue line 1":
            count = 0
            for i in range(index1 + 1, len(times)):
                count += 1
            rev_count = 0
            for i in range(index2 + 1, len(rev_times)):
                rev_count += 1
            if time1 in times:
                if count >= 3:
                    print ("The next metro towards Noida Electronic City:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]), minutes_to_hhmm(times[index1 + 2]), minutes_to_hhmm(times[index1 + 3]), "...")
                    print(" ")
                if count == 2:
                    print ("The next metro towards Noida Electronic City:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]), minutes_to_hhmm(times[index1 + 2]))
                    print(" ")
                if count == 1:
                    print ("The next metro towards Noida Electronic City:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]))
                    print(" ")
                if count == 0:
                    print ("The next metro towards Noida Electronic City:", minutes_to_hhmm(time1))
                    print ("No More Metros")
                    print(" ")
            else:
                print("No More Metros towards Noida Electronic City")
                print(" ")
            if time2 in rev_times:
                if rev_count >= 3:
                    print ("The next metro towards Dwarka Sector 21:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]), minutes_to_hhmm(rev_times[index2 + 2]), minutes_to_hhmm(rev_times[index2 + 3]), "...")
                    print(" ")
                if rev_count == 2:
                    print ("The next metro towards Dwarka Sector 21:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]), minutes_to_hhmm(rev_times[index2 + 2]))
                    print(" ")
                if rev_count == 1:
                    print ("The next metro towards Dwarka Sector 21:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]))
                    print(" ")
                if rev_count == 0:
                    print ("The next metro towards Dwarka Sector 21:", minutes_to_hhmm(time2))
                    print ("No More Metros")
                    print(" ")
            else:
                print("No More Metros towards Dwarka Sector 21")
                print(" ")
    elif line == "Blue line 2":
            count = 0
            for i in range(index1 + 1, len(times)):
                count += 1
            rev_count = 0
            for i in range(index2 + 1, len(rev_times)):
                rev_count += 1
            if time1 in times:
                if count >= 3:
                    print ("The next metro towards Vaishali:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]), minutes_to_hhmm(times[index1 + 2]), minutes_to_hhmm(times[index1 + 3]), "...")
                    print(" ")
                if count == 2:
                    print ("The next metro towards Vaishali:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]), minutes_to_hhmm(times[index1 + 2]))
                    print(" ")
                if count == 1:
                    print ("The next metro towards Vaishali:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]))
                    print(" ")
                if count == 0:
                    print ("The next metro towards Vaishali:", minutes_to_hhmm(time1))
                    print ("No More Metros")
                    print(" ")
            else:
                print("No More Metros towards Vaishali")
                print(" ")
            if time2 in rev_times:
                if rev_count >= 3:
                    print ("The next metro towards Yamuna Bank:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]), minutes_to_hhmm(rev_times[index2 + 2]), minutes_to_hhmm(rev_times[index2 + 3]), "...")
                    print(" ")
                if rev_count == 2:
                    print ("The next metro towards Yamuna Bank:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]), minutes_to_hhmm(rev_times[index2 + 2]))
                    print(" ")
                if rev_count == 1:
                    print ("The next metro towards Yamuna Bank:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]))
                    print(" ")
                if rev_count == 0:
                    print ("The next metro towards Yamuna Bank:", minutes_to_hhmm(time2))
                    print ("No More Metros")
                    print(" ")
            else:
                print("No More Metros towards Yamuna Bank")
                print(" ")
    else:
            count = 0
            for i in range(index1 + 1, len(times)):
                count += 1
            rev_count = 0
            for i in range(index2 + 1, len(rev_times)):
                rev_count += 1
            if time1 in times: 
                if count >= 3:
                    print ("The next metro towards Botanical Garden:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]), minutes_to_hhmm(times[index1 + 2]), minutes_to_hhmm(times[index1 + 3]), "...")
                    print(" ")
                if count == 2:
                    print ("The next metro towards Botanical Garden:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]), minutes_to_hhmm(times[index1 + 2]))
                    print(" ")
                if count == 1:
                    print ("The next metro towards Botanical Garden:", minutes_to_hhmm(time1))
                    print ("Next metros at", minutes_to_hhmm(times[index1 + 1]))
                    print(" ")
                if count == 0:
                    print ("The next metro towards Botanical Garden:", minutes_to_hhmm(time1))
                    print ("No More Metros")
                    print(" ")
            else:
                print("No More Metros towards Botanical Garden")
                print(" ")
            if time2 in rev_times:
                if rev_count >= 3:
                    print ("The next metro towards Janakpuri West:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]), minutes_to_hhmm(rev_times[index2 + 2]), minutes_to_hhmm(rev_times[index2 + 3]), "...")
                    print(" ")
                if rev_count == 2:
                    print ("The next metro towards Janakpuri West:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]), minutes_to_hhmm(rev_times[index2 + 2]))
                    print(" ")
                if rev_count == 1:
                    print ("The next metro towards Janakpuri West:", minutes_to_hhmm(time2))
                    print ("Next metros at", minutes_to_hhmm(rev_times[index2 + 1]))
                    print(" ")
                if rev_count == 0:
                    print ("The next metro towards Janakpuri West:", minutes_to_hhmm(time2))
                    print ("No More Metros")
                    print(" ")
            else:
                print("No More Metros towards Janakpuri West")
                print(" ")

"""Main function containing inputs for Metro TImings Calculator(Question 1)"""  
def main():
    print ("Inputs for Metro Timing Calculator")
    station_name = input("Enter the station name:").strip()
    assert station_name in (Blue1_stations + Blue2_stations + Magenta_line_stations), "Please enter the correct station name" 
    line = input("Enter the line station is on:").strip()
    assert line in ["Blue line 1", "Blue line 2", "Magenta"], "Please enter on of these lines: Blue line 1, Blue line 2, Magenta"
    while True:
        current_time = input("Current time (HH:MM): ").strip()
        try:
            assert len(current_time) == 5 and current_time[2] == ":"
            hh = int(current_time[:2])
            mm = int(current_time[3:])

            assert 0 <= hh <= 23
            assert 0 <= mm <= 59
            
            break 

        except:
            print("Invalid time! Please enter time in HH:MM format (e.g., 09:45).")
    minutes_time = hhmm_to_minutes(current_time)
    gap, rev_gap = time_calculator(station_name, line)
    times, rev_times = list_of_all_possible_times(gap, rev_gap)
    shortest(times, rev_times, minutes_time, line)
###### REMOVE THE HASTAG TO RUN METRO TIMINGS CALCULATOR
#main()

"""Return list of lines that contain the station."""
def find_lines_for_station(station):
    lines = []
    if station in Blue1_stations:
        lines.append("Blue line 1")
    if station in Blue2_stations:
        lines.append("Blue line 2")
    if station in Magenta_line_stations:
        lines.append("Magenta")
    return lines

"""Returns the index of station on the line"""
def index_on_line(station, line):
    if line == "Blue line 1":
        return Blue1_stations.index(station)
    if line == "Blue line 2":
        return Blue2_stations.index(station)
    if line == "Magenta":
        return Magenta_line_stations.index(station)

"""Returns the list of times for line"""
def Times_list(line):
    if line == "Blue line 1":
        return Blue1_times
    if line == "Blue line 2":
        return Blue2_times
    if line == "Magenta":
        return Magenta_times

def stations_list_for_line(line):
    if line == "Blue line 1":
        return Blue1_stations
    if line == "Blue line 2":
        return Blue2_stations
    if line == "Magenta":
        return Magenta_line_stations
    raise ValueError("unknown line") 

"""time between immediate adjacent indices (|starting_station-destination_station| == 1)."""
def travel_minutes_between_adjacent(starting_station, destination_station, times_list):
    if starting_station < destination_station:
        return times_list[starting_station]
    else:
        return times_list[destination_station]

def get_stations_between(starting_station, starting_line, destination_station, destination_line):
    assert starting_line == destination_line
    stations = stations_list_for_line(starting_line)
    i = stations.index(starting_station)
    j = stations.index(destination_station)
    seq = []
    if j > i:
        step = 1
    else:
        step = -1
    cur = i
    seq.append(stations[cur])
    while cur != j:
        cur += step
        seq.append(stations[cur])
    return seq

"""Return a list of station names that are interchange and are in both lines."""
def direct_interchange_stations(line_a, line_b):
    common = []
    stations_a = stations_list_for_line(line_a)
    stations_b = stations_list_for_line(line_b)
    # Interchange is your global list of interchange station names.
    for st in Interchange:
        if st in stations_a and st in stations_b:
            common.append(st)
    return common

def possible_routes(source_station, destination_station):
    all_possible_routes = []
    starting_lines_list = find_lines_for_station(source_station)
    destination_lines_list = find_lines_for_station(destination_station)
    if not starting_lines_list or not destination_lines_list:
        return all_possible_routes
    # 0-interchange routes
    for current_starting_line in starting_lines_list:
        if current_starting_line in destination_lines_list:
            stations_sequence_for_leg = get_stations_between(source_station, current_starting_line,destination_station, current_starting_line)
            estimated_total_minutes = 0
            times_for_this_line = Times_list(current_starting_line)
            for position_index in range(0, len(stations_sequence_for_leg) - 1):
                station_a = stations_sequence_for_leg[position_index]
                station_b = stations_sequence_for_leg[position_index + 1]
                index_a = stations_list_for_line(current_starting_line).index(station_a)
                index_b = stations_list_for_line(current_starting_line).index(station_b)
                segment_minutes = travel_minutes_between_adjacent(index_a, index_b, times_for_this_line)
                estimated_total_minutes = estimated_total_minutes + segment_minutes
            legs_description = [(current_starting_line, stations_sequence_for_leg)]
            all_possible_routes.append((legs_description, 0, estimated_total_minutes))
    # 1-interchange routes (estimate uses flat 5-minute transfer)
    for s_line in starting_lines_list:
        for d_line in destination_lines_list:
            if s_line == d_line:
                continue
            interchange_list = direct_interchange_stations(s_line, d_line)
            if not interchange_list:
                continue
            for interchange_station in interchange_list:
                if source_station == interchange_station:
                    leg1_sequence = [source_station]
                else:
                    leg1_sequence = get_stations_between(source_station, s_line, interchange_station, s_line)
                if interchange_station == destination_station:
                    leg2_sequence = [destination_station]
                else:
                    leg2_sequence = get_stations_between(interchange_station, d_line, destination_station, d_line)
                estimated_total_minutes = 0
                leg1_times_list = Times_list(s_line)
                for p in range(0, len(leg1_sequence) - 1):
                    a_st = leg1_sequence[p]
                    b_st = leg1_sequence[p + 1]
                    a_idx = stations_list_for_line(s_line).index(a_st)
                    b_idx = stations_list_for_line(s_line).index(b_st)
                    estimated_total_minutes += travel_minutes_between_adjacent(a_idx, b_idx, leg1_times_list)
                estimated_total_minutes += 5
                leg2_times_list = Times_list(d_line)
                for p in range(0, len(leg2_sequence) - 1):
                    a_st = leg2_sequence[p]
                    b_st = leg2_sequence[p + 1]
                    a_idx = stations_list_for_line(d_line).index(a_st)
                    b_idx = stations_list_for_line(d_line).index(b_st)
                    estimated_total_minutes += travel_minutes_between_adjacent(a_idx, b_idx, leg2_times_list)
                legs_description = [(s_line, leg1_sequence), (d_line, leg2_sequence)]
                all_possible_routes.append((legs_description, 1, estimated_total_minutes))
    # 2-interchange routes (flat estimate)
    all_lines_list = ["Blue line 1", "Blue line 2", "Magenta"]
    for s_line in starting_lines_list:
        for d_line in destination_lines_list:
            if s_line == d_line:
                continue
            for middle_line in all_lines_list:
                if middle_line == s_line or middle_line == d_line:
                    pass
                first_interchange_list = direct_interchange_stations(s_line, middle_line)
                second_interchange_list = direct_interchange_stations(middle_line, d_line)
                if not first_interchange_list or not second_interchange_list:
                    continue
                for first_interchange in first_interchange_list:
                    for second_interchange in second_interchange_list:
                        if source_station == first_interchange:
                            leg1_sequence = [source_station]
                        else:
                            leg1_sequence = get_stations_between(source_station, s_line, first_interchange, s_line)
                        if first_interchange == second_interchange:
                            leg2_sequence = [first_interchange]
                        else:
                            leg2_sequence = get_stations_between(first_interchange, middle_line, second_interchange, middle_line)
                        if second_interchange == destination_station:
                            leg3_sequence = [destination_station]
                        else:
                            leg3_sequence = get_stations_between(second_interchange, d_line, destination_station, d_line)
                        estimated_total_minutes = 0
                        leg1_times = Times_list(s_line)
                        for p in range(0, len(leg1_sequence) - 1):
                            a_st = leg1_sequence[p]
                            b_st = leg1_sequence[p + 1]
                            a_idx = stations_list_for_line(s_line).index(a_st)
                            b_idx = stations_list_for_line(s_line).index(b_st)
                            estimated_total_minutes += travel_minutes_between_adjacent(a_idx, b_idx, leg1_times)
                        estimated_total_minutes += 5
                        leg2_times = Times_list(middle_line)
                        for p in range(0, len(leg2_sequence) - 1):
                            a_st = leg2_sequence[p]
                            b_st = leg2_sequence[p + 1]
                            a_idx = stations_list_for_line(middle_line).index(a_st)
                            b_idx = stations_list_for_line(middle_line).index(b_st)
                            estimated_total_minutes += travel_minutes_between_adjacent(a_idx, b_idx, leg2_times)
                        estimated_total_minutes += 5
                        leg3_times = Times_list(d_line)
                        for p in range(0, len(leg3_sequence) - 1):
                            a_st = leg3_sequence[p]
                            b_st = leg3_sequence[p + 1]
                            a_idx = stations_list_for_line(d_line).index(a_st)
                            b_idx = stations_list_for_line(d_line).index(b_st)
                            estimated_total_minutes += travel_minutes_between_adjacent(a_idx, b_idx, leg3_times)
                        legs_description = [(s_line, leg1_sequence), (middle_line, leg2_sequence), (d_line, leg3_sequence)]
                        all_possible_routes.append((legs_description, 2, estimated_total_minutes))
    return all_possible_routes

"""Takes the inputs with asserts and Try/Except"""
def inputs():
    print("User Input:")
    source_station = input("Source: ").strip()
    assert source_station in (Blue1_stations + Blue2_stations + Magenta_line_stations), "Please enter the correct station name" 
    destination_station = input("Destination: ").strip()
    assert destination_station in (Blue1_stations + Blue2_stations + Magenta_line_stations), "Please enter the correct station name"
    while True:
        travel_time = input("Time of travel (HH:MM): ").strip()
        try:
            assert len(travel_time) == 5 and travel_time[2] == ":"
            hh = int(travel_time[:2])
            mm = int(travel_time[3:])

            assert 0 <= hh <= 23
            assert 0 <= mm <= 59
            
            break 

        except:
            print("Invalid time! Please enter time in HH:MM format (e.g., 09:45).")
    return source_station, destination_station, travel_time

"""picks the best route from all the possible routes formed in above function"""
def pick_best_route(routes):
    if not routes:
        return None
    routes_sorted = sorted(routes, key=lambda r: (r[1], r[2]))
    return routes_sorted[0]

"""Calculates the Fare for the journey"""
def compute_fare_minutes(legs, start_time_str):
    try:
        start_minutes = hhmm_to_minutes(start_time_str)
    except Exception:
        start_minutes = hhmm_to_minutes("00:00")

    ready_time = start_minutes

    for leg_index, leg in enumerate(legs):
        try:
            line_name, station_sequence = leg
        except Exception:
            return None
        if len(station_sequence) > 1:
            try:
                full_line = stations_list_for_line(line_name)
                a_idx = full_line.index(station_sequence[0])
                b_idx = full_line.index(station_sequence[1])
                direction = "forward" if b_idx > a_idx else "reverse"
            except Exception:
                direction = "forward"
        else:
            direction = "forward"
        head = station_sequence[0] if station_sequence else None
        if head is None:
            return None
        try:
            gap, rev_gap = time_calculator(head, line_name)
            times_forward, times_reverse = list_of_all_possible_times(gap, rev_gap)
            timetable = times_forward if direction == "forward" else times_reverse
        except Exception:
            timetable = []
        next_dep = None
        for t in timetable:
            if t >= ready_time:
                next_dep = t
                break
        if next_dep is None:
            return None
        now = next_dep
        try:
            times_for_line = Times_list(line_name)
        except Exception:
            times_for_line = []
        for i in range(max(0, len(station_sequence) - 1)):
            s_a = station_sequence[i]
            s_b = station_sequence[i + 1]
            try:
                idx_a = stations_list_for_line(line_name).index(s_a)
                idx_b = stations_list_for_line(line_name).index(s_b)
                seg_mins = travel_minutes_between_adjacent(idx_a, idx_b, times_for_line)
            except Exception:
                seg_mins = 0
            now += seg_mins

        arrival_at_leg_end = now
        if leg_index < len(legs) - 1:
            arrival_at_leg_end += 5
        ready_time = arrival_at_leg_end
    total_minutes = ready_time - start_minutes
    if total_minutes < 0:
        total_minutes = abs(total_minutes)
    return int(total_minutes)

"""The whole logic is inside this funtion"""
def solution(legs, start_time_str):
    start_minutes = hhmm_to_minutes(start_time_str)
    if start_minutes < 360 or start_minutes > 1380:
        print("No service available at this time (Metro runs 06:00–23:00).")
        return

    print("Journey Plan:")

    try:
        first_leg_line, first_leg_seq = legs[0]
        start_station = first_leg_seq[0]
    except:
        print("Invalid route data")
        return

    if first_leg_line == "Blue line 1":
        start_line_print = "Blue Line 1"
    elif first_leg_line == "Blue line 2":
        start_line_print = "Blue Line 2"
    else:
        start_line_print = "Magenta Line"

    print("Start at", start_station, "(", start_line_print, ")")

    try:
        current_time = hhmm_to_minutes(start_time_str)
    except:
        current_time = hhmm_to_minutes("00:00")

    arrival_time_at_leg_end = current_time
    
    for leg_index, item in enumerate(legs):
        try:
            line_name, station_sequence = item
        except:
            continue

        if len(station_sequence) > 1:
            try:
                full_list_for_line = stations_list_for_line(line_name)
                idx_first = full_list_for_line.index(station_sequence[0])
                idx_second = full_list_for_line.index(station_sequence[1])
                if idx_second > idx_first:
                    direction = "forward"
                else:
                    direction = "reverse"
            except:
                direction = "forward"
        else:
            direction = "forward"

        try:
            gap, rev_gap = time_calculator(station_sequence[0], line_name)
            times_forward, times_reverse = list_of_all_possible_times(gap, rev_gap)
            if direction == "forward":
                search_times = times_forward
            else:
                search_times = times_reverse
        except:
            search_times = []

        next_departure = None
        for tt in search_times:
            if tt >= arrival_time_at_leg_end:
                next_departure = tt
                break

        if next_departure is None:
            printed_line_name = (
                "Blue Line 1" if line_name == "Blue line 1"
                else "Blue Line 2" if line_name == "Blue line 2"
                else "Magenta Line"
            )
            print(
                "No service available from",
                station_sequence[0],
                "on",
                printed_line_name,
                "after",
                minutes_to_hhmm(arrival_time_at_leg_end)
            )
            return

        if leg_index == 0:
            print("Next metro at", minutes_to_hhmm(next_departure))
        else:
            printed_line_name = (
                "Blue Line 1" if line_name == "Blue line 1"
                else "Blue Line 2" if line_name == "Blue line 2"
                else "Magenta Line"
            )
            print("Transfer to", printed_line_name)
            print("Next", printed_line_name.split()[0], "metro departs at", minutes_to_hhmm(next_departure))

        cur_time = next_departure

        try:
            times_for_this_line = Times_list(line_name)
        except:
            times_for_this_line = []

        for seg_index in range(len(station_sequence) - 1):
            sta_a = station_sequence[seg_index]
            sta_b = station_sequence[seg_index + 1]
            try:
                idx_a = stations_list_for_line(line_name).index(sta_a)
                idx_b = stations_list_for_line(line_name).index(sta_b)
                seg_minutes = travel_minutes_between_adjacent(idx_a, idx_b, times_for_this_line)
            except:
                seg_minutes = 0
            cur_time += seg_minutes

        arrival_time_at_leg_end = cur_time

        last_station_of_leg = station_sequence[-1]
        print("Arrive at", last_station_of_leg, "at", minutes_to_hhmm(arrival_time_at_leg_end))

        if leg_index < len(legs) - 1:
            arrival_time_at_leg_end = arrival_time_at_leg_end + 5

    total_travel_minutes = arrival_time_at_leg_end - hhmm_to_minutes(start_time_str)

    if total_travel_minutes < 0:
        total_travel_minutes = abs(total_travel_minutes)

    print("Total travel time:", str(total_travel_minutes) + " minutes")
    try:
        fare_value = compute_fare_minutes(legs, start_time_str)
    except:
        fare_value = None

    if fare_value is None:
        print("Fare could not be calculated.")
    else:
        print(f"Fare: ₹{fare_value}")

"""Finds the best routes from given routes"""
def find_route_simple(source, destination, start_time_str):
    routes = possible_routes(source, destination)
    best = pick_best_route(routes)
    if not best:
        print("No suitable route found.")
        return
    legs, interchanges, minutes = best
    solution(legs, start_time_str)

###### REMOVE THE HASTAGS TO RUN JOURNEY ROUTE CALCULATOR
#source, destination, start_time = inputs()
#find_route_simple(source, destination, start_time)