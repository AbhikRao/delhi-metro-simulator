Data Sources:

    All the data regarding stations, time taken from on station to other, interchange delay and interchange stations were taken from Delhi metro app

Assumptions:
1)  - for Fare calculator i have taken 1 rupeess for each min travelled, so if a persons journey takes 88 minutes their fare will be 88 rupeess 
2)  - I jave taken 3 lines- Blue line 1, Blue line 2 and Magenta line.
        Blue line 1 consists of all the stations from Dwarka Sector 21 to Noida Electronic City in a straight line.
        Blue line 2 consists of all the stations from Dwarka Sector 21 to Vaishali in a straight line.
        Magenta line consists of just simple Magenata line.
    - So if you have a station which is on Blue line 1 or Blue line 2 according to how i have defined the lines, you 'll need to input the lane as Blue line 1 or Blue line 2 accordingly.
    - Also it would matter what lane you input for a station which is an interchange station. if you give lane input as "Blue line 1"and station as "Yamuna Bank" you will get the times for metros towards Dwarka Sector 21 and Noida Electronic City.
    - Similarly if you give lane as "Blue line 2" and station as "Yamuna Bank" you will get metro times for Dwarka Sector 21 and Vaishali.
    - In data i have taken lines as Blue1 and Blue2 but in input you will have to give lines as Blue line 1 and Blue line 2, with l small and space between wach word.

3)  - 6 to 11 theres no service. however, if a person is standing on platform on lets say a station 12 mins apart from dwarka sector
    21  then they will get the metro at 11:04 and that will be the last metro they get on that station.
    - If a person arrives at an exchange station in question 2 after 11 pm they wont get any metro service.
    - The metros start at 6:00 AM and end at 22:52 PM



4) Interchange time takes as 5 mins for each interchange station.

How to use the program:
Runnig Metro Journey Planer runs the Fare calculator
1)   To run the Metro Timings function, remove hastag from line 320.

2)   To run the Rider Journey Planar function remove hastag froom last two lines, it will also un fare calculator and output the result at the end of outputs of Rider Journey Planar.

How to give inputs:
3)  The names of stations should be of similar format with first letter of all the words capital and 1 whitespace between every word, except for station "Dabri Mor – Janakpuri South". Any letter except first should be small.

4)  The names of line should be one of these, with exact spelling-[Magenta,Blue line 1,Blue line 2]
s
5)  Time should be input in 24 hr format andd should be of this format - HH:MM where no h or m should be left, type 0 if hr or min < 10, example - 09:03 ir 13:05 etc.Also all the inputs should be digits with a semicolon in between.