# Some of These Games are Not Like the Others

Boardgamegeek is one of if not the primary board gaming website on the internet. One of it's primary features is a database of all board games. Games are classified using a variety of methods and users can rate games on a scale of 1-10. For a while I have wondered how much you can rely on those classifications as a reliable source of information on what a user is likely to enjoy. 

## Mechanics Vs Categories

The classifications groups I'll be looking at here are the Mechanics and Categories. The distinction is a little fuzzy. However, generally speaking categories primarily consist of themes (Zombies, American Civil War, Abstract) and groupings of how the game is played (dice, cards, real time). Mechanics on the other hand are tend to including things like physical actions the player must do (flicking, drawing, rolling dice), the relationship between players (cooperative games, games with teams), or systems the players/characters might interact with (negotiation, movement points, trick taking). In certain places on the site mechanics are referred to as mechanisms instead.

## Process
In May of 2025 I downloaded all accessible reviews for the top 1000 games in addition to their categories and mechanics. Then, for each pair of games I found all reviewers who reviewed both games. Then, I found the correlation between mutual reviewers scores for each pair of games.

## Filtering
I probably should have expected the initial outcome of matching every correlation but the results were functionally useless. All of the top correlations are different variations, expansions, editions of the same game.

| Rank |                                     Game 1 |                                 Game 2 | Correlation | Mutual Reviewers |
|-----:|-------------------------------------------:|---------------------------------------:|------------:|-----------------:|
|    1 | Shadows of Brimstone: City of the Ancients |  Shadows of Brimstone: Swamps of Death |    0.962268 |           1996.0 |
|    2 |                         Imperium: Classics |                      Imperium: Legends |    0.939025 |           3274.0 |
|    3 |      Disney Villainous: Wicked to the Core | Disney Villainous: Evil Comes Prepared |    0.921603 |           3612.0 |
|    4 |     Disney Villainous: Evil Comes Prepared |  Disney Villainous: Perfectly Wretched |    0.910355 |           2938.0 |
|    5 |                  Summoner Wars: Master Set |                          Summoner Wars |    0.904321 |           3399.0 |

To avoid this problem I filtered out connected games. That gave me this list.
| Rank |                                        Game 1 |                                 Game 2 | Correlation | Mutual Reviewers |
|-----:|----------------------------------------------:|---------------------------------------:|------------:|-----------------:|
|    1 |                              **Squad Leader** |       Marvel Zombies: A Zombicide Game |    0.891739 |             20.0 |
|    2 |                              **Squad Leader** |                  Hoplomachus: Victorum |    0.826902 |             31.0 |
|    3 |                      **D-Day at Omaha Beach** |       Marvel Zombies: A Zombicide Game |    0.816293 |             25.0 |
|    4 |                      **D-Day at Omaha Beach** |                Circadians: First Light |    0.814348 |             53.0 |
|    5 |                      **D-Day at Omaha Beach** |                     Zombicide: Invader |    0.813419 |             49.0 |
|    6 |                        Zombicide: 2nd Edition |                       **Squad Leader** |    0.808105 |             47.0 |
|    7 |                                  Last Bastion |          **Combat Commander: Pacific** |    0.800617 |             48.0 |
|    8 |                                  Legacy of Yu |                 Arcadia Quest: Inferno |    0.796583 |             60.0 |
|    9 |                                  Last Bastion |                               Up Front |    0.795486 |             44.0 |
|   10 |                         **Imperial Struggle** | Disney Villainous: Evil Comes Prepared |    0.795342 |             59.0 |
|   11 |                      **D-Day at Omaha Beach** |  Disney Villainous: Perfectly Wretched |    0.792315 |             32.0 |
|   12 |                      Dominant Species: Marine |               **D-Day at Omaha Beach** |    0.791883 |             85.0 |
|   13 |    Railroad Ink Challenge: Lush Green Edition |               **D-Day at Omaha Beach** |    0.791433 |             26.0 |
|   14 | The Elder Scrolls: Betrayal of the Second Era |                **Hannibal & Hamilcar** |    0.787470 |             26.0 |
|   15 |                      **D-Day at Omaha Beach** |                        Galactic Cruise |    0.784571 |             17.0 |

One thing I noticed first is that compared to the previous list this list has very few mutual reviewers. Additionally, all but 2 of the top 15 involve a very complicated historical war game as one of the members. I began to wonder if this was really a true relationship or just statistical noise resulting from low sample sizes.

To test that I set a filter where I was only going to look at games that had at least 1000 mutual reviews.
| Rank |           Game 1 |        Game 2 | Correlation | Mutual Reviewers |
|-----:|-----------------:|--------------:|------------:|-----------------:|
|    1 |            TZAAR |         DVONN |    0.675875 |           2446.0 |
|    2 |            YINSH |         DVONN |    0.637248 |           3649.0 |
|    3 |            YINSH |         TZAAR |    0.636701 |           2995.0 |
|    4 |        Antiquity | Roads & Boats |    0.610288 |           1841.0 |
|    5 | Fire in the Lake |    Cuba Libre |    0.603540 |           1216.0 |

While not as linked as in the first step, all of these games are by shared designers (the first 4) or part of a game "system" (all but #4). Clearly this limitation is too strict. Therefore my next step was to require 100 mutual reviews instead.

| Rank |                                     Game 1 |              Game 2 | Correlation | Mutual Reviewers |
|-----:|-------------------------------------------:|--------------------:|------------:|-----------------:|
|    1 |                     Aeon Trespass: Odyssey | High Frontier 4 All |    0.744499 |            101.0 |
|    2 |                  Heroes of Land, Air & Sea | Hannibal & Hamilcar |    0.743495 |            114.0 |
|    3 | Shadows of Brimstone: City of the Ancients |        Last Bastion |    0.712625 |            174.0 |
|    4 |      Shadows of Brimstone: Swamps of Death |        Last Bastion |    0.702615 |            122.0 |
|    5 |      Disney Villainous: Perfectly Wretched |  Zombicide: Invader |    0.701202 |            110.0 |

This list feels more reasonable to me. Still a bit of an emphasis on complicated games right near the review limit but the themes are at least more varied.

I was also curious about games that were inversely correlated (if you like A you're less likely to enjoy B).
| Rank |                        Game 1 |                    Game 2 | Correlation | Mutual Reviewers |
|-----:|------------------------------:|--------------------------:|------------:|-----------------:|
|    1 | Descent: Journeys in the Dark |                 Zoo Vadis |   -0.098133 |            139.0 |
|    2 |                     Indonesia |              Challengers! |   -0.093786 |            461.0 |
|    3 |                  Bomb Busters | City of the Big Shoulders |   -0.078733 |            173.0 |
|    4 |                  Bomb Busters |                  Cribbage |   -0.072841 |            269.0 |
|    5 |        Kingdom Death: Monster |             World Wonders |   -0.067605 |            348.0 |

This list seem reasonable to me. These are largely very different games in terms of weight, theming, and playstyle. Because I limited my analysis to the top 1000 games, there aren't any games that the BGG community generally dislikes (such as Monopoly) to build correlations with.

## Categories

I then tried to answer the question "which categories are the most and least predictive". To this I looked at the average correlation between games which shared that category.

![Extreme Categories](./images/Extreme_Category.png)

The error bars represent a 95th percentile confidence interval and the colored bars which do not cross that line are significantly more or less correlated than any two arbitrary games. While many of these results are significant zombie games seem to be particularly highly correlated with each other.

Next, I looked at if there was a relationship between the number of shared categories and the correlation between two games. Ultimately, the results are very weak (R^2^ = 0.02) and unlikely to be statistically significant.

![Category Trend](./images/Category_Trend.png)

Finally, I was curious about which games are the most and least representative of their categories. So for each category I found the game that had the highest average correlation with other games in that category and which game had the lowest average. As before "connected" games were removed.

![Category Boxplot](./images/Category_Boxplot.png)

The text on this graph is hard to read but I think some interesting results are that Magic: the Gathering is tagged with four categories (Card Game, Collectible Components, Fantasy, and Fighting) and for all four of those categories it is the game in that category that is least correlated with other games in that category. On the flip side Disney Villainous: Perfectly Wretched is tagged with three categories (Card Game, Fantasy, and Movies / TV / Radio theme) and it is the game in each of those categories which is most strongly correlated with the other games in that category.


## Mechanics
I repeated a similar analysis for the mechanics. Looking first at which mechanics had the highest and lowest correlation between their games.

![Extreme Machanics](./images/Extreme_Mechanics.png)

Because there are many more mechanics, each mechanic generally has fewer games in it, leading to larger uncertainties and less statistically significant results.

Again, the relationship between the number of shared mechanics and the correlation in ratings is very weak (R^2^ = 0.033) and unlikely to be statistically significant.

![Mechanic Trend](./images/Mechanic_Trend.png)

Looking at the game that had the highest average correlation with other games using that mechanic and which game had the lowest average I again saw some notable clustering.

![Mechanic Boxplot](./images/Mechanic_Boxplot.png)

Magic: the Gathering has the lowest intra-mechanic correlation for eight of it's nine mechanics (Hand Management, Take That, Income, Tags, Closed Drafting, Deck Construction, Betting and Bluffing, and Interrupts). Player elimination (which is only a factor in some non-two player versions) is the only mechanic which it is not the least correlated for.

Gloomhaven has the lowest intra-mechanic correlation for seven mechanics (Campaign/Battle Card Driven, Card Play Conflict Resolution, Action Retrieval, Line of Sight, Narrative Choice/Paragraph, Communication Limits, as well as Critical Hits and Failures). But in it's defense, it contains of 24 different mechanics so that is a much lower percentage of it's overall mechanics.

### Rating Distributions
One reason these two games may show up so prominently is because they seem to have a different rating distribution. Almost every other game I could find has a relatively gaussian looking distribution. However, Magic looks like a gaussian centered at 8 except for a disproportionate number of 10's and Gloomhaven looks more like a exponential curve maxing out at 10. 
![RatingDist](./images/rating_distributions.png)

In fact, of the 1000 games I looked at only 14 have more ratings of 10 than 9.

1) Gloomhaven has more 10's (22055) than 9's (18008)
2) Twilight Imperium: Fourth Edition has more 10's (8565) than 9's (7133)
3) Frosthaven has more 10's (4040) than 9's (2215)
4) Oathsworn: Into the Deepwood has more 10's (2378) than 9's (1736)
5) Kingdom Death: Monster has more 10's (3960) than 9's (2380)
6) Blood on the Clocktower has more 10's (2841) than 9's (1742)
7) Magic: The Gathering has more 10's (6612) than 9's (6508)
8) Go has more 10's (4057) than 9's (2142)
9) Chess has more 10's (5560) than 9's (3782)
10) Advanced Squad Leader has more 10's (1055) than 9's (796)
11) Aeon Trespass: Odyssey has more 10's (1383) than 9's (622)
12) The Elder Scrolls: Betrayal of the Second Era has more 10's (833) than 9's (589)
13) Arydia: The Paths We Dare Tread has more 10's (880) than 9's (555)
14) High Frontier 4 All has more 10's (573) than 9's (563)

## Takeaway
Ultimately, my primary takeaway is that the category and mechanic classifications on Board Game Geek are not particularly strong predictors of what games someone will like.
