def wrong():
    print("No, dear player! This answer is wrong!")
    print("Here is the total amount of money you are taking home: ")
def quit1():
    print("Dear player, thanks for playing Kaun Banega Crorepati!")
    print("Here is the total amount of money you are taking home: ")
print("Welcome to the famous quiz show, Kaun Banega Crorepati, or KBC!")
no_prize = "Rs. 0"
first_prize = "Rs. 1000"
second_prize = "Rs. 2000"
third_prize = "Rs. 3000"
fourth_prize = "Rs. 5000"
fifth_prize = "Rs. 10000"
sixth_prize = "Rs. 20000"
seventh_prize = "Rs. 40000"
eighth_prize = "Rs. 80000"
ninth_prize = "Rs. 160000"
tenth_prize = "Rs. 320000"
eleventh_prize = "Rs. 640000"
twelveth_prize = "Rs. 1250000"
thirteenth_prize = "Rs. 2500000"
fourteenth_prize = "Rs. 5000000"
fifteenth_prize = "Rs. 10000000"
sixteenth_prize = "Rs. 70000000"
super_prize = "A Tesla car and an Ather Rizta Bike!"
print("Note: Before starting, we would like to tell you that you can also quit. To quit, please write \"I quit!\".")
print("To give the answers, you must exactly write the answer without writing the option number. \n For example, if the answer is 'c) Hindi', then write only \"Hindi\".")
useranswer_1 = input("""International Literacy Day is observed on:
a) Sep 8
b) Nov 28
c) May 2
d) Sep 22
Your answer here: """)
match useranswer_1:
    case "Sep 8":
        print("Very good! You have won Rs. 1000!")
        print("Here is your next question: ")
        useranswer2 = input("""The language of Lakshadweep, a union territory of India, is:
a) Tamil
b) Hindi
c) Malayalam
d) Telugu
Your answer here: """)
        match useranswer2:
            case "Malayalam":
                print("Nice! You have won Rs. 2000!")
                print("Here is your next question: ")
                useranswer3 = input("""In which group of places the Kumbha Mela is held every twelve years:
a) Ujjain, Puri, Prayagraj, Haridwar
b) Prayagraj, Haridwar, Ujjain, Nasik
c) Rameshwaram, Puri, Badrinath, Dwarika
d) Chittakoot, Ujjain, Prayagraj, Haridwar
Your answer here: """)
                match useranswer3:
                    case "Prayagraj, Haridwar, Ujjain, Nasik":
                        print("Good going! You have won Rs. 3000!")
                        print("Here is your next question: ")
                        useranswer4 = input("""Bahubali festival is related to:
a) Islam
b) Hinduism
c) Buddhism
d) Jainism
Your answer here: """)
                        match useranswer4:
                            case "Islam":
                                wrong()
                                print(third_prize)
                            case "Hinduism":
                                wrong()
                                print(third_prize)
                            case "Buddhism":
                                wrong()
                                print(third_prize)
                            case "Jainism":
                                print("Correct! You have won Rs. 5000")
                                print("Here is your next question: ")
                                useranswer5 = input("""Which day is observed as World Standards Day:
a) June 26
b) Oct 14
c) Nov 15
d) Dec 2
Your answer here: """)
                                match useranswer5:
                                    case "June 26":
                                        wrong()
                                        print(fourth_prize)
                                    case "Oct 14":
                                        print("`That's right! You have won", fifth_prize)
                                        print("Here is your next question: ")
                                        kbc6 = input("""Which of the following was the theme of the World Red Cross and Red Crescent Day:
a) 'Dignity for all- focus on women'
b) 'Dignity for all - focus on children'
c) 'Focus on health for all'
d) 'Nourishment for all-focus on children'
Your answer here: """)
                                        match kbc6:
                                            case "'Dignity for all - focus on women'":
                                                wrong()
                                                print(fifth_prize)
                                            case "I quit!":
                                                quit1()
                                                print(fifth_prize)
                                            case "'Dignity for all - focus on children'":
                                                print("Nice! You have won", sixth_prize)
                                                print("Here is your next question: ")
                                                kbc7 = input('''Sep 27 is celebrated every year as:
a) Teacher's day
b) National Integration Day
c) World Tourism Day
d) International Literacy Day
Your answer here: ''')
                                                match kbc7:
                                                    case "I quit!":
                                                        quit1()
                                                        print(sixth_prize)
                                                    case "Teacher's Day":
                                                        wrong()
                                                        print(sixth_prize)
                                                    case "National Integration Day":
                                                        wrong()
                                                        print(sixth_prize)
                                                    case "World Tourism Day":
                                                        print("Very good! You have won: ", seventh_prize)
                                                        print("Here is your next question: ")
                                                        kbc8 = input("""Who is the author of 'Manas Ka-Hans':
a) Khushwant Singh
b) Prem Chand
c) Jayashankar Prasad
d) Amrit Lal Nagar
Your answer here: """)
                                                        match kbc8:
                                                            case "Khushwant Singh":
                                                                wrong()
                                                                print(seventh_prize)
                                                            case "Prem Chand":
                                                                wrong()
                                                                print(seventh_prize)
                                                            case "Jayashankar Singh":
                                                                wrong()
                                                                print(seventh_prize)
                                                            case "I quit!":
                                                                quit1()
                                                                print(seventh_prize)
                                                            case "Amrit Lal Nagar":
                                                                print("Nice! You have won: ", eighth_prize)
                                                                print("Here is your next question: ")
                                                                kbc9 = input("""The death anniversary of which of the following leaders is observed as Martyr's Day:
a) Smt. Indira Gandhi
b) Pt. Jawaharlal Nehru
c) Mahatma Gandhi
d) Lal Bahadur Shashtri
Your answer here: """)
                                                                match kbc9:
                                                                    case "Smt. Indira Gandhi":
                                                                        wrong()
                                                                        print(eighth_prize)
                                                                    case "Pt. Jawaharlal Nehru":
                                                                        wrong()
                                                                        print(eighth_prize)
                                                                    case "Mahatma Gandhi":
                                                                        print("Correct! You have won: ", ninth_prize)
                                                                        print("Here is the next question: ")
                                                                        kbc10 = input("""Who is the author of the epic "Meghdoot":
a) Vishakadatta
b) Valmiki
c) Banabhatta
d) Kalidas
Your answer here: """)
                                                                        match kbc10:
                                                                            case "I quit!":
                                                                                quit1()
                                                                                print(ninth_prize)
                                                                            case "Vishakadatta":
                                                                                wrong()
                                                                                print(ninth_prize)
                                                                            case "Valmiki":
                                                                                wrong()
                                                                                print(ninth_prize)
                                                                            case "Banabatta":
                                                                                wrong()
                                                                                print(ninth_prize)
                                                                            case "Kalidas":
                                                                                print("Very very good! You have won: ", tenth_prize)
                                                                                print("Now it's time for a moment that takes your heartbeats away, the time for the Super Sawaal!!!")
                                                                                print("""In this question, you will not get any options, and even if you give the wrong answer, you can play the rest of the game!
If you don't know the answer, please type "I don't know", and you will get to play the rest of the game.
You can't quit in this question.
Well, here is your Super Sawaal: """)
                                                                                print("Which state was the first Indian state to issue photo identity cards to its voters?")
                                                                                superanswer = input ("Your answer here: ")
                                                                                if superanswer == "Haryana":
                                                                                    print("Great! Now, you have won something except money. It is: ",super_prize)
                                                                                elif superanswer == "I don't know!":
                                                                                    print("It's okay! The answer is \"Haryana\". You can still continue to play!")
                                                                                else:
                                                                                    print("Wrong! The answer is \"Haryana\"!")
                                                                                print("Here is your eleventh question: ")
                                                                                kbc11 = input("""'Good Friday' is observed to celebrate the event of:
a) birth of Jesus Christ
b) birth of St. Peter
c) crucification of Jesus Christ
d) rebirth of Jesus Christ
Your answer here: """)
                                                                                match kbc11:
                                                                                    case "I quit!":
                                                                                        quit1()
                                                                                        print(tenth_prize)
                                                                                    case "birth of Jesus Christ":
                                                                                        wrong()
                                                                                        print(tenth_prize)
                                                                                    case "birth of St. Peter":
                                                                                        wrong()
                                                                                        print(tenth_prize)
                                                                                    case "crucification of Jesus Christ":
                                                                                        print("Correct! You have won: ", eleventh_prize)
                                                                                        print("Here is your next question: ")
                                                                                        kbc12 = input("""Who is the author of the book "Amrit Ki Ore":
a) Mukesh Kumar
b) Narendra Mohan
c) Upendra Nath
d) Nirad C. Choudhary
Your answer here: """)
                                                                                        match kbc12:
                                                                                            case "I quit!":
                                                                                                quit1()
                                                                                                print(eleventh_prize)
                                                                                            case "Mukesh Kumar":
                                                                                                wrong()
                                                                                                print(eleventh_prize)
                                                                                            case "Narendra Mohan":
                                                                                                print("True! You have won: ", twelveth_prize)
                                                                                                print("The next question is: ")
                                                                                                kbc13 = input('''Which of the following is observed as Sports Day every year:
a) Apr 22
b) July 26
c) Aug 29
d) Oct 2
Your answer here: ''')
                                                                                                match kbc13:
                                                                                                    case "I quit!":
                                                                                                        quit1()
                                                                                                        print(twelveth_prize)
                                                                                                    case "Aug 29":
                                                                                                        print("Wonderful! You have won: ", thirteenth_prize)
                                                                                                        print("Your next question is as follows: ")
                                                                                                        kbc14 = input("""World Health Day is observed on:
a) Apr 7
b) Mar 6
c) Mar 15
d) Apr 28
Your answer here: """)
                                                                                                        match kbc14:
                                                                                                            case "I quit!":
                                                                                                                quit1()
                                                                                                                print(thirteenth_prize)
                                                                                                            case "Apr 7":
                                                                                                                print("Great, man! You have won: ", fourteenth_prize)
                                                                                                                print("Here is the question which guarantees you 1 crore rupees: ")
                                                                                                                secondbigquestion = input("""Pongal is a popular festival of which state:
a) Karnataka
b) Kerala
c) Tamil Nadu
d) Andhra Pradesh
Your answer here: """)
                                                                                                                match secondbigquestion:
                                                                                                                    case "Tamil Nadu":
                                                                                                                        print("Good! You have won: ", fifteenth_prize)
                                                                                                                        print("Here is the final question of this day, the last question of KBC!")
                                                                                                                        finalquestion = input("""Ghototkach in Mahabharata was the son of:
a) Duuryodhana
b) Arjuna
c) Yudhisthir
d) Bhima
Your answer here: """)
                                                                                                                        match finalquestion:
                                                                                                                            case "I quit!":
                                                                                                                                quit1()
                                                                                                                                print(fifteenth_prize)
                                                                                                                            case "Bhima":
                                                                                                                                print('Very very good! You have won 7 crores!!!')
                                                                                                                                print("Thanks for getting your knowledge tested through this python-made KBC! We wish you luck for the rest of your life!")
                                                                                                                            case "Arjuna":
                                                                                                                                wrong()
                                                                                                                                print(fifteenth_prize)
                                                                                                                            case "Duryodhana":
                                                                                                                                wrong()
                                                                                                                                print(fifteenth_prize)
                                                                                                                            case "Yudhisthir":
                                                                                                                                wrong()
                                                                                                                                print(fifteenth_prize)
                                                                                                                    case "I quit!":
                                                                                                                        quit1()
                                                                                                                        print(fourteenth_prize)
                                                                                                                    case "Karnataka":
                                                                                                                        wrong()
                                                                                                                        print(fourteenth_prize)
                                                                                                                    case "Kerala":
                                                                                                                        wrong()
                                                                                                                        print(fourteenth_prize)
                                                                                                                    case "Andhra Pradesh":
                                                                                                                        wrong()
                                                                                                                        print(fourteenth_prize)
                                                                                                            case "Mar 6":
                                                                                                                wrong()
                                                                                                                print(thirteenth_prize)
                                                                                                            case "Mar 15":
                                                                                                                wrong()
                                                                                                                print(thirteenth_prize)
                                                                                                            case "Apr 28":
                                                                                                                wrong()
                                                                                                                print(thirteenth_prize)
                                                                                                    case "Apr 22":
                                                                                                        wrong()
                                                                                                        print(twelveth_prize)
                                                                                                    case "July 26":
                                                                                                        wrong()
                                                                                                        print(twelveth_prize)
                                                                                                    case "Oct 2":
                                                                                                        wrong()
                                                                                                        print(twelveth_prize)
                                                                                            case "Upendra Nath":
                                                                                                wrong()
                                                                                                print(eleventh_prize)
                                                                                            case "Nirad C. Choudhary":
                                                                                                wrong()
                                                                                                print(eleventh_prize)
                                                                                    case "rebirth of Jesus Christ":
                                                                                        wrong()
                                                                                        print(tenth_prize)
                                                                    case " Lal Bahadur Shashtri":
                                                                        wrong()
                                                                        print(eighth_prize)
                                                                    case "I quit!":
                                                                        quit1()
                                                                        print(eighth_prize)
                                                    case "International Literacy Day":
                                                        wrong()
                                                        print(sixth_prize)
                                            case "'Focus on health for all'":
                                                wrong()
                                                print(fifth_prize)
                                            case "'Nourishment for all - focus on children'":
                                                wrong()
                                                print(fifth_prize)
                                    case "I quit!":
                                        quit1()
                                        print(fourth_prize)
                                    case "Nov 15":
                                        wrong()
                                        print(fourth_prize)
                                    case "Dec 2":
                                        wrong()
                                        print(fourth_prize)
                            case "I quit!":
                                quit1()
                                print(third_prize)
                    case "Ujjain, Puri, Prayagraj, Haridwar":
                        wrong()
                        print(second_prize)
                    case "Rameshwaram, Puri, Badrinath, Dwarika":
                        wrong()
                        print(second_prize)
                    case "Chittakoot, Ujjain, Prayagraj, Haridwar":
                        wrong()
                        print(second_prize)
                    case "I quit!":
                        quit1()
                        print(second_prize)
            case "Tamil":
               wrong()
               print(first_prize)
            case "Hindi":
               wrong()
               print(first_prize)
            case "Telugu":
               wrong()
               print(first_prize)
            case "I quit!":
                quit1()
                print(first_prize)
    case "Nov 28":
        wrong()
        print(no_prize)
    case "May 2":
        wrong()
        print(no_prize)
    case "Sep 22":
        wrong()
        print(no_prize)
    case "I quit!":
        quit1()
        print(no_prize)
print("You will get your payment and all the prizes you have won tomorrow morning! Bye!")
