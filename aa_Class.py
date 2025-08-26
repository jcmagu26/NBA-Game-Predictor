'''
Jane Maguire
Spring 2023
CS 152 B - Project 10

This file creates a NBA_Team parent class and then a child for each team in the NBA. In the parent class there is a compare function 
that uses an equation to compare the two teams statistics against each other and pick a winner. In each child class the teams statistics
are initailized. This module is then run in another file in order to print teh results.

To run this file in the command line type:
aa_Class.py
'''

import random

class NBA_Team:
    def __init__(self, win_pct, rebounds, assists, turnovers, steals, blocks, off_rating, def_rating, shooting, logo):
        '''Initializes the statistics each team will have'''
        self.win_pct = win_pct
        self.rebounds = rebounds
        self.assists = assists
        self.turnovers = turnovers
        self.steals = steals
        self.blocks = blocks
        self.off_rating = off_rating
        self.def_rating = def_rating
        self.shooting = shooting
        self.logo = logo


    def compare(self, other_team):
        '''This function creates a mathmatatical to compare two teams and choose the winner'''
        my_score = self.win_pct + self.rebounds + self.assists - self.turnovers + self.steals + self.blocks - self.off_rating - self.def_rating + random.randint(1, 10)
        their_score = other_team.win_pct + other_team.rebounds + other_team.assists - other_team.turnovers + other_team.steals + other_team.blocks - other_team.off_rating - other_team.def_rating + random.randint(1, 10)
        if my_score > their_score:
            return f"The {self.__class__.__name__} will beat the {other_team.__class__.__name__}"
        elif my_score < their_score:
            return f"The {other_team.__class__.__name__} will beat the {self.__class__.__name__}"
        else:
            return "Both teams have the same score"
        
        
    def get_stats_dict(self):
        '''This is a get function that gets a dictionary of a teams statistics'''
        stats_dict = {'win_pct': self.win_pct,
                      'rebounds': self.rebounds,
                      'assists': self.assists,
                      'turnovers': self.turnovers,
                      'steals': self.steals,
                      'blocks': self.blocks,
                      'off_rating': self.off_rating,
                      'def_rating': self.def_rating,
                      'shooting': self.shooting}
        return stats_dict
    

class Atlanta_Hawks(NBA_Team):
    '''Initializing Atlanta Hawks Statistics'''
    def __init__(self):
        super().__init__(.500, .499, 24.9, 12.9, 7.2, 4.9, 7, 22, .481, 'hawks.png')
    
class Boston_Celtics(NBA_Team):
    '''Initializing Boston Celtics Statistics'''
    def __init__(self):
        super().__init__(.695, .504, 26.7, 13.4, 6.4, 5.3, 2, 2, .476, 'celtics.png')

class Brooklyn_Nets(NBA_Team):
    '''Initializing Brooklyn Nets Statistics'''
    def __init__(self):
        super().__init__(.549, .469, 25.5, 13.8, 7.1, 6.1, 12, 16, .487, 'nets.png')

class Charlotte_Hornets(NBA_Team):
    '''Initializing Charlotte Hornets Statistics'''
    def __init__(self):
        super().__init__(.329, .494, 25.1, 14.2, 7.7, 5.2, 30, 20, .457, 'hornets.png')

class Chicago_Bulls(NBA_Team):
    '''Initializing Chicago Bulls Statistics'''
    def __init__(self):
        super().__init__(.488, .490, 24.4, 13.3, 7.8, 4.6, 24, 5, .490, 'bulls.png')

class Cleveland_Cavaliers(NBA_Team):
    '''Initializing Clevland Cavaliers Statistics'''
    def __init__(self):
        super().__init__(.622, .496, 24.9, 13.4, 7.2, 4.7, 8, 1, .487, 'cavs.png')

class Dallas_Mavericks(NBA_Team):
    '''Initializing Dallas Mavericks Statistics'''
    def __init__(self):
        super().__init__(.463, .473, 22.9, 12.2, 6.3, 3.7, 6, 25, .475, 'mavs.png')

class Denver_Nuggets(NBA_Team):
    '''Initializing Denver Nuggets Statistics'''
    def __init__(self):
        super().__init__(.646, .514, 28.8, 14.4, 7.5, 4.4, 5, 15, .504, 'nuggets.png')

class Detroit_Pistons(NBA_Team):
    '''Initializing Detroit Pistons Statistics'''
    def __init__(self):
        super().__init__(.207, .492, 23.0, 15.1, 7.0, 3.8, 28, 27, .454, 'pistons.png')

class Golden_State_Warriors(NBA_Team):
    '''Initializing Golden State Warriors Statistics'''
    def __init__(self):
        super().__init__(.537, .496, 29.7, 16.3, 7.2, 4.0, 10, 14, .479, 'warriors.png')

class Houston_Rockets(NBA_Team):
    '''Initializing Houston Rockets Statistics'''
    def __init__(self):
        super().__init__(.268, .531, 22.4, 16.2, 7.3, 4.6, 27, 29, .457, 'rockets.png')

class Indiana_Pacers(NBA_Team):
    '''Initializing Indiana Pacers Statistics'''
    def __init__(self):
        super().__init__(.427, .482, 27.0, 14.9, 7.7, 5.8, 21, 26, .469, 'pacers.png')

class Los_Angeles_Clippers(NBA_Team):
    '''Initializing Los Angeles Clippers Statistics'''
    def __init__(self):
        super().__init__(.537, .506, 23.8, 14.2, 7.1, 4.4, 17, 17, .476, 'clippers.png')

class Los_Angeles_Lakers(NBA_Team):
    def __init__(self):
        super().__init__(.524, .509, 25.2, 14.2, 6.4, 4.7, 19, 12, .481, 'lakers.png')

class Memphis_Grizzlies(NBA_Team):
    '''Initializing Memphis Grizzlies Statistics'''
    def __init__(self):
        super().__init__(.622, .509, 26.0, 13.5, 8.2, 5.7, 11, 3, .474, 'grizzlies.png')

class Miami_Heat(NBA_Team):
    '''Initializing Miami Heat Statistics'''
    def __init__(self):
        super().__init__(.537, .496, 23.9, 13.5, 8.0, 2.9, 25, 9, .461, 'heat.png')

class Milwaukee_Bucks(NBA_Team):
    '''Initializing Milwaukee Bucks Statistics'''
    def __init__(self):
        super().__init__(.707, .523, 25.9, 14.6, 6.3, 4.9, 15, 4, .474, 'bucks.png')

class Minnesota_Timberwolves(NBA_Team):
    '''Initializing Minnesota Timberwolves Statistics'''
    def __init__(self):
        super().__init__(.512, .483, 26.1, 15.4, 8.0, 5.5, 23, 10, .489, 'timbs.png')

class New_Orleans_Pelicans(NBA_Team):
    '''Initializing New Orleans Pelicans Statistics'''
    def __init__(self):
        super().__init__(.512, .511, 25.9, 14.5, 8.3, 4.1, 20, 6, .480, 'pelicans.png')
        
class New_York_Knicks(NBA_Team):
    '''Initializing New York Knicks Statistics'''
    def __init__(self):
        super().__init__(.573, .522, 22.8, 13.1, 6.6, 4.1, 4, 19, .468, 'knicks.png')

class Oklahoma_City_Thunder(NBA_Team):
    '''Initializing Oklahoma City Thunder Statistics'''
    def __init__(self):
        super().__init__(.488, .484, 24.4, 13.0, 8.2, 4.2, 16, 13, .464, 'okc.png')

class Orlando_Magic (NBA_Team):
    '''Initializing Orlando Magic Statistics'''
    def __init__(self):
        super().__init__(.415, .507, 23.2, 15.1, 7.4, 4.7, 26, 18, .470, 'magic.png')

class Philadelphia_76ers(NBA_Team):
    '''Initializing Philadelphia 76ers Statistics'''
    def __init__(self):
        super().__init__(.659, .497, 23, 13.7, 7.8, 4.8, 3, 8, .487, 'philly.png')

class Phoenix_Suns(NBA_Team):
    '''Initializing Pheonix Suns Statistics'''
    def __init__(self):
        super().__init__(.549, .506, 27.3, 13.5, 7.1, 5.3, 14, 7, .469, 'suns.png')

class Portland_Trail_Blazers(NBA_Team):
    '''Initializing Portland Trail Blazers Statistics'''
    def __init__(self):
        super().__init__(.402, .485, 24.4, 14.5, 6.7, 4.6, 18, 28, .474, 'trailblazers.png')

class Sacramento_Kings(NBA_Team):
    '''Initializing Sacremento Kings Statistics'''
    def __init__(self):
        super().__init__(.585, .501, 27.1, 13.5, 7.1, 3.4, 1, 24, .493, 'kings.png')

class San_Antonio_Spurs(NBA_Team):
    '''Initializing San Antonio Spurs Statistics'''
    def __init__(self):
        super().__init__(.268, .495, 27.2, 15.3, 7.0, 3.9, 29, 30, .465, 'spurs.png')

class Toronto_Raptors(NBA_Team):
    '''Initializing Toronto Raptors Statistics'''
    def __init__(self):
        super().__init__(.500, .504, 23.9, 11.7, 9.4, 5.2, 13, 11, .458, 'raptors.png')

class Utah_Jazz(NBA_Team):
    '''Initializing Utah Jazz Statistics'''
    def __init__(self):
        super().__init__(.451, .511, 26.0, 15.4, 6.1, 5.2, 9, 23, .473, 'jazz.png')

class Washington_Wizards(NBA_Team):
    '''Initializing Washington Wizards Statistics'''
    def __init__(self):
        super().__init__(.427, .506, 25.4, 14.1, 6.8, 5.2, 22, 21, .485, 'wizards.png')


# Test Code Used
#hawks = Atlanta_Hawks()
#celtics = Boston_Celtics()
# bulls = Chicago_Bulls()
# bucks = Milwaukee_Bucks()

# print(hawks.compare(celtics))
# print(bulls.compare(celtics))
# print(bucks.compare(celtics))
# print(bucks.compare(hawks))

# hawks = Atlanta_Hawks()
# hawks.plot_bar_chart()