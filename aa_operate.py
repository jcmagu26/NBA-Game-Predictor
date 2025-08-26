'''
Jane Maguire
Spring 2023
CS 152-B Project 10

This file initialized all of the teams defined from the aa_Class file and then uses tkinter to creat a visual. This visual allows
for the two teams to be entered by a user and then prints out all their statsistics, a winner of the matchup, and each teams logo.

To run this file in the command line type:
aa_operate.py
'''

from tkinter import *
from tkinter.ttk import *
from aa_Class import *

class TeamComparison:
    def __init__(self):
        '''Initializes a dictionary of team names and their corresponding class names'''
        self.team_classes = {
            'Atlanta Hawks': Atlanta_Hawks,
            'Boston Celtics': Boston_Celtics,
            'Brooklyn Nets': Brooklyn_Nets,
            'Charlotte Hornets': Charlotte_Hornets,
            'Chicago Bulls': Chicago_Bulls,
            'Cleveland Cavaliers': Cleveland_Cavaliers,
            'Dallas Mavericks': Dallas_Mavericks,
            'Denver Nuggets': Denver_Nuggets, 
            'Detroit Pistons': Detroit_Pistons,
            'Golden State Warriors': Golden_State_Warriors,
            'Houston Rockets': Houston_Rockets,
            'Indiana Pacers': Indiana_Pacers,
            'Los Angeles Clippers': Los_Angeles_Clippers,
            'Los Angeles Lakers': Los_Angeles_Lakers,
            'Memphis Grizzlies': Memphis_Grizzlies,
            'Miami Heat': Miami_Heat,
            'Milwaukee Bucks': Milwaukee_Bucks,
            'Minnesota Timberwolves': Minnesota_Timberwolves,
            'New Orleans Pelicans': New_Orleans_Pelicans,
            'New York Knicks': New_York_Knicks,
            'Oklahoma City Thunder': Oklahoma_City_Thunder,
            'Orlando Magic': Orlando_Magic,
            'Philadelphia 76ers': Philadelphia_76ers,
            'Phoenix Suns': Phoenix_Suns,
            'Portland Trail Blazers': Portland_Trail_Blazers,
            'Sacramento Kings': Sacramento_Kings,
            'San Antonio Spurs': San_Antonio_Spurs,
            'Toronto Raptors': Toronto_Raptors,
            'Utah Jazz': Utah_Jazz,
            'Washington Wizards': Washington_Wizards
        }
        

        # Create the main window and widgets
        self.win = Tk()
        self.win.title("NBA Team Comparison")
        self.win.geometry("1175x800")

        self.basketball_image = PhotoImage(file="basketball1.png").subsample(7)
        self.basketball_label = Label(self.win, image=self.basketball_image)
        self.basketball_label.pack(pady=10)
        
        self.team1_label = Label(self.win, text="Enter Team 1:")
        self.team1_label.pack(pady=10)
        
        self.team1_entry = Entry(self.win)
        self.team1_entry.pack()
        
        self.team2_label = Label(self.win, text="Enter Team 2:")
        self.team2_label.pack(pady=10)
        
        self.team2_entry = Entry(self.win)
        self.team2_entry.pack()
        
        self.compare_button = Button(self.win, text="Compare", command=self.compare_teams)
        self.compare_button.pack(pady=20)
        
        self.result_label = Label(self.win, text="")
        self.result_label.pack()

        self.team1_label = Label(self.win, text="To see full stats scroll to the right")
        self.team1_label.pack(pady=10)


        # Create the Treeview widget
        self.tree = Treeview(self.win, columns=('team', 'win_pct', 'rebounds', 'assists', 'turnovers', 'steals', 'blocks', 'off_rating', 'def_rating', 'shooting'))
        self.tree.heading('#0', text='Team')
        self.tree.heading('#1', text='Win Percentage')
        self.tree.heading('#2', text='Rebounds per game')
        self.tree.heading('#3', text='Assists per game')
        self.tree.heading('#4', text='Turnovers per game')
        self.tree.heading('#5', text='Steals per game')
        self.tree.heading('#6', text='Blocks per game')
        self.tree.heading('#7', text='Team Offensive Rating Overall')
        self.tree.heading('#8', text='Team Defensive Rating Overall')
        self.tree.heading('#9', text='Team Shooting Percentage')
        self.tree.pack(pady=20)
        
        # Start the main event loop
        self.win.mainloop()


    def compare_teams(self):
        '''Compares the two imputed teams based on their team statistics'''
        # Get the team names entered by the user
        team1_name = self.team1_entry.get()
        team2_name = self.team2_entry.get()

        # Get the corresponding team classes from the dictionary
        team1_class = globals()[team1_name.replace(' ', '_')]
        team2_class = globals()[team2_name.replace(' ', '_')]

        # If both teams are valid, create instances and compare them
        if team1_class and team2_class:
            team1 = team1_class()
            team2 = team2_class()
            result = team1.compare(team2)

            # Clear any existing items in the Treeview
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Add the team1 statistics to the Treeview
            team1_stats = ( team1_name, team1.win_pct, team1.rebounds, team1.assists, team1.turnovers, team1.steals, team1.blocks, team1.off_rating, team1.def_rating, team1.shooting)
            self.tree.insert('', 'end', text=team1_stats[0], values=team1_stats[1:])

            # Add the team2 statistics to the Treeview
            team2_stats = ( team2_name, team2.win_pct, team2.rebounds, team2.assists, team2.turnovers, team2.steals, team2.blocks, team2.off_rating, team2.def_rating, team2.shooting)
            self.tree.insert( '','end', text=team2_stats[0], values=team2_stats[1:])

            self.team1_image = PhotoImage(file=team1.logo).subsample(1)
            self.team1_label = Label(self.win,  image=self.team1_image)
            self.team1_label.place(x=15, y=15)

            self.team2_image = PhotoImage(file=team2.logo).subsample(1)
            self.team2_label = Label(self.win, image=self.team2_image)
            self.team2_label.place(x=850, y=15)


        else:
            result = "Invalid team names entered."
        
        # Display the result to the user
        self.result_label.config(text=result)


# Call to the main fucntion to run the code
def main():
    comparison = TeamComparison()
    return comparison

if __name__ == "__main__":
    main()

