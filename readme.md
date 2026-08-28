Working of Question 1:
    For this question first i loaded the data in lists it included all the station names according to lines and the times between them.
    Then i calculated the time taken by metro to go from starting station like Dwarka Sector 21 to our target station and i subtracted this from the total time taken by metro on that line to get the time from other side.
    Then i created a list of all the times when metro will reach at our target station, i added the gap variable which is time taken by metro from starting to our station and then added it to 6:00 and then subsequently added 8 or 4 min as per the peak hours to get a list of all the times a metro will reach during the day.
    Then i just calculated which time did we need by iterating through the list and returned that time plus 3 more times.
    After this i did some error handling and border cases that may cause errors.
Working of Question 2:
    For this question first i looked at which lines the source and destination are on.
    I used the same lists of stations per line that i loaded for question 1.
    Then i checked if source and destination are on the same line. If they are, i just create a single-leg route and calculate time like question 1.
    If they are on different lines, i try to make routes with one interchange (and a fallback two-interchange check).
    find the lines for the source station and the destination station using find_lines_for_station().
    if they share a line then build same-line route (zero interchange).
    otherwise for each pair of source_line and dest_line:
    get common stations between the two lines (interchanges).
    if the pair is Blue & Magenta, keep only Janakpuri West and Botanical Garden as interchanges.
    for each allowed interchange io build a 2-leg route:
    leg1 = stations on source_line from source → ic
    leg2 = stations on dest_line from ic → destination
    add that route to the candidate list.
    try two-interchange routes only if needed — but since Blue and Magenta only have two real interchanges this is good.
    for each candidate route compute:
    waiting time at origin (using the line and arrival time at platform),
    in-train travel time (sum of segment times for the leg),
    interchange delay (fixed per interchange,Janakpuri West = 7, Botanical Garden = 5),
    waiting time on the next line after interchange.
    sum waiting + in-train + interchange delays to get total travel minutes. 
    convert to arrival hh:mm with minutes_to_hhmm().
    sort routes by total travel minutes (and optionally by fewer transfers) and return the best ones.
    example-
     source = Dwarka Sector 21 (Blue), destination = Kalkaji Mandir (Magenta), start = 10:59
     candidate interchanges checked: Janakpuri West, Botanical Garden (only these two)
     compute wait at Dwarka (headway), travel to interchange, add interchange delay, wait for Magenta, travel to Kalkaji, get arrival time

Data Sources:
    All the data regarding stations, time taken from on station to other, interchange delay and interchange stations were taken from Delhi metro app

Assumptions:
1)  - I jave taken 3 lines- Blue line 1, Blue line 2 and Magenta line.
        Blue line 1 consists of all the stations from Dwarka Sector 21 to Noida Electronic City in a straight line.
        Blue line 2 consists of all the stations from Dwarka Sector 21 to Vaishali in a straight line.
        Magenta line consists of just simple Magenata line.
    - So if you have a station which is on Blue line 1 or Blue line 2 according to how i have defined the lines, you 'll need to input the lane as Blue line 1 or Blue line 2 accordingly.
    - Also it would matter what lane you input for a station which is an interchange station. if you give lane input as "Blue line 1"and station as "Yamuna Bank" you will get the times for metros towards Dwarka Sector 21 and Noida Electronic City.
    - Similarly if you give lane as "Blue line 2" and station as "Yamuna Bank" you will get metro times for Dwarka Sector 21 and Vaishali.
    - In data i have taken lines as Blue1 and Blue2 but in input you will have to give lines as Blue line 1 and Blue line 2, with l small and space between wach word.

2)  - 6 to 11 theres no service. however, if a person is standing on platform on lets say a station 12 mins apart from dwarka sector
    21  then they will get the metro at 11:04 and that will be the last metro they get on that station.
    - If a person arrives at an exchange station in question 2 after 11 pm they wont get any metro service.
    - The metros start at 6:00 AM and end at 22:52 PM

3)  - for Fare calculator i have taken 1 rupeess for each min travelled, so if a persons journey takes 88 minutes their fare will be 88 rupeess 

4) Interchange time takes as 5 mins for each interchange station.
How to use the program:
1)   To run the Metro Timings function, remove hastag from line 320.

2)   To run the Rider Journey Planar function remove hastag froom last two lines, it will also un fare calculator and output the result at the end of outputs of Rider Journey Planar.

How to give inputs:
3)  The names of stations should be of similar format with first letter of all the words capital and 1 whitespace between every word, except for station "Dabri Mor – Janakpuri South". Any letter except first should be small.

4)  The names of line should be one of these, with exact spelling-[Magenta,Blue line 1,Blue line 2]

5)  Time should be input in 24 hr format andd should be of this format - HH:MM where no h or m should be left, type 0 if hr or min < 10, example - 09:03 ir 13:05 etc.Also all the inputs should be digits with a semicolon in between.