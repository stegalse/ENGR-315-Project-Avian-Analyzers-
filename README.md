# ENGR-315-Project-Avian-Analyzers-

Samantha Stegall, Flint Gashaw, Jillian Davis 
Dr. M. Ceylan Morgul
ENGR 315 Computational Methods in Engineering

Project Title: Bird Insights from the Deepwater Horizon Oil Spill
Team Name: Avian Analyzers 

Sub-Task 2: Objective and Motivation
Our group decided to analyze a dataset that recorded the number of dead birds collected by a Natural Resource Damage Assessment group (NRDA) after the Deepwater Horizon (DWH) oil spill. Birds are an important part of any ecosystem for a number of reasons, such as dispersing seeds, controlling pest populations, and pollinating plants. When a catastrophic human error such as an oil spill occurs, it is important to analyze how it affects the environment short- and long-term. Our group cares about the environment and would like to see how an oil spill quantitatively affects the ecosystem, specifically the birds. Most of the data collected was meant to be utilized as part of the avian injury quantification reports, recording information such as the number of birds collected, decomposition of the birds, location of collection, species, and much more. Most of the information that will likely be used for this analysis could be the date and location of collection, collector and collection group, species of bird, and position of the bird.
Dataset: Department of the Interior - DWH NRDA Collected Dead Birds (https://catalog.data.gov/dataset/dwh-nrda-collected-dead-birds?from_hint=eyJxIjoiYmlyZHMiLCJzb3J0IjoicmVsZXZhbmNlIn0%3D) 

Question 1: How did the number of land birds vs. pelagic birds collected change over time? 
Using the date collected, this question could show the long-term effects of oil spills on land and sea birds and how long it takes to fully clean up an oil spill. The data would first need to count the number of each bird group collected on each day because currently the data shows every bird collected. Using a two sample t-test, the list can be used to compare the amount of birds of each group collected at the beginning of the datasheet to the end of the collection period. 

Question 2: What area were the rail birds and raptor birds scavenged the most? 
This question uses the extrapolation area, scavenging of the birds, and bird groups. This looks at the effect of the oil spill on the small birds and larger, predatory birds in each respective area. Answering this question could require a one-sided t-test, comparing the maximum of one area’s skeletal birds to others. 

Question 3: What species within each bird group was collected the most? 
By looking at the species and bird group, we can see which species were affected the most by the oil spill. 
This question could likely be answered by counting the number of each species within each group, then comparing those totals to find the maximum number of species within each group. For just the land bird group, either the northern cardinal or pesserine could have been collected the most. 


Sub-Task 3 + 4: Implementation Details

Question 1: How did the number of land birds vs. pelagic birds collected change over time?
The number of land birds and pelagic birds over time, that data will help analysis because it will allow us to see how the collected birds changed over the time period they started collecting them. Found by using Panda functions to sort the .csv file by column name and creating separate columns for each bird group and counting the number of birds collected each day. Then a two-sample t-test was used to compare the average number of birds collected throughout the collection period. For the t-test, the null hypothesis states that there is no significant difference in the amount of land vs. pelagic birds collected each month. The alternative hypothesis is that there is a significant difference in the number of each bird type collected each month. If the p value for either test is lower than 0.05, then the null hypothesis is rejected and the alternative hypothesis is accepted. Python packages scipy, numpy, and matplotlib were imported for analysis. A plot comparing the number of land vs pelagic birds over time was created to visually show how the number of each bird group collected changes over time. 


Question 2: What area were the rail birds and raptor birds scavenged the most? 
Metrics to be calculated from the data: 
Similarly to Question 1, a list would need to be made of tuples for each collection of rail birds and raptor birds (2 lists total). Then, an if/elif statement would need to be written to count the number of each type of scavenged bird collected (freshly dead, no scavenging, lightly scavenged, heavily scavenged, mummified). This statement would need to include the area of each collection in the tallying. Using this information, a one sided t-test could be performed to compare the level of scavenging for each bird in each area, then perform another to compare the results from each bird. 
No additional python packages would be useful for analysis. 
Could make plots similar to one in Question 1 that shows the scavenging level in each area for each bird. 


Question 3: What species within each bird group was collected the most? 
Metrics to be calculated from the data: 
The metrics that will be calculated would be the number of each species and what group they belong to. From there that would help us analyze which species of the land birds were most affected and what species of pelagic birds were most affected.
Would first need to make separate lists for each bird group. An if/elif statement would then need to be created to count the number of birds in each species within each group. Then, another if/else statement would need to be made to compare the count for each species, where the species with the highest count would eventually be printed for each bird group. 
We could look at populations for each species to see how the oil spill affected the bird populations, but that is not really necessary. It could add a level of complexity if needed. 
A bar graph showing the species collected the most within each bird group could be a useful visual representation of the dataset. 


Sub-Task 6: Results 

Question 1: How did the number of land birds vs. pelagic birds collected change over time?
Land Birds: t = 0.8353, p = 0.4454
Pelagic Birds: t = 1.8611, p = 0.1495
Since both p values are higher than 0.05, the null hypothesis is rejected. There is no evidence that there is a meaningful statistical difference in the amount of land and pelagic birds collected per month. The t values have a difference of 1.0258 mostly due to the 2-3 months where pelagic birds were collected more, as seen in the plot. 

Question 2: What area were the rail and raptor birds scavenged the most? 
Method/Metrics: Using `pandas`, records were filtered for `rail` and `raptor` classifications within `BirdGroup` and grouped by `Extrapolation Area` to evaluate scavenging counts across geographic zones. A one-sided independent t-test was conducted to compare area-level scavenging counts between rail and raptor birds with the results being (Rail vs Raptor Area Scavenging) -> t-stat: 0.7111, p-value: 0.2408. Rail birds experienced the highest scavenging totals in the North Texas-West Louisiana area, whereas raptor birds peaked in Pensacola.

Question 3: What species within each bird group was collected the most?
Methods/ Metrics: Using pandas to count the number of each species collected within each bird group, then compared each to find the species with the highest bird count. 2 tables were generated, one including unidentified birds and one filtering them out. When including unidentified birds they make up the largest group of land birds collected. When filtering them out, pigeons are the most collected land bird. 

In table form right now. Could be changed to a visualized plot (most likely bar graph)

Collected Species per Bird Group including unidentified species
                 Species BirdGroup  counts
           Laughing Gull      Gull    2737
           Brown Pelican   Pelican     622
           Black Skimmer      Tern     303
         Northern Gannet   Pelagic     178
            Clapper Rail      Rail     141
        Tricolored Heron     Wader      40
Double-crested Cormorant Cormorant      37
 Passerine; Unidentified      Land      36
             Common Loon LoonGrebe      32
              Sanderling     Shore      18
                 Mallard Waterfowl      15
                  Osprey    Raptor       8
                  
Collected Species per Bird Group excluded unidentified species
                 Species BirdGroup  counts
           Laughing Gull      Gull    2737
           Brown Pelican   Pelican     622
           Black Skimmer      Tern     303
         Northern Gannet   Pelagic     178
            Clapper Rail      Rail     141
        Tricolored Heron     Wader      40
Double-crested Cormorant Cormorant      37
             Common Loon LoonGrebe      32
             Rock Pigeon      Land      24
              Sanderling     Shore      18
                 Mallard Waterfowl      15
                  Osprey    Raptor       8
Did you find the relationships among the variables that you expected? Can a clear conclusion or trend be seen (yes/no)? If yes, then justify and defend the conclusion. If no, then what additional analysis or information might be required to better answer the question?
Most collected bird in total was the Laughing Gull in the Gull group, and the least was the Osprey in the Raptor group. For someone familiar with the habits of different birds species, this wouldn't be surprising. Laughing Gulls are coastal birds that eat anything they can find [5]. A bird like that has a higher likelihood of coming across dead animals and other contaminated objects that would also be effected by the oil spill. Raptors on the other hand, specifically Osprey, eat live fish [6]. There diet leads them to come in contact with less animals effected by the oil spill. 

Sub-Task 7: Conclusions 
Actions to be completed (after this phase): 
- Add dataset to repo
- Convert dataset to list with useable data
- Start answering questions
- Start with Q3 b/c it will likely be the easiest to answer

No issues encountered yet. 


References: 
[1] 	“BP Deepwater Horizon gulf oil spill spreads from Louisiana to the beaches of Alabama and Florida,” The Telegraph. Accessed: Dec. 06, 2026. [Online]. Available: https://www.telegraph.co.uk/news/earth/earthpicturegalleries/7810862/BP-Deepwater-Horizon-gulf-oil-spill-spreads-from-Louisiana-to-the-beaches-of-Alabama-and-Florida.html?image=4. 
[2] 	Jack Brook, “15 Years After Deepwater Horizon Oil Spill, Lawsuits Stall and Restoration Is Incomplete,” Boston Herald. Accessed: Dec. 06, 2026. [Online]. Available: https://www.bostonherald.com/2025/04/21/deepwater-horizon-anniversary/. 
[3] 	R. Pallardy, “Deepwater Horizon Oil Spill,” Encyclopaedia Britannica. Britannica, Oct. 23, 2024. Accessed: Dec. 06, 2026. [Online]. Available: https://www.britannica.com/event/Deepwater-Horizon-oil-spill. 
[4] 	T. Sutherland, “DWH NRDA Collected Dead Birds,” Data.gov. Accessed: Dec. 06, 2026. [Online]. Available: http://catalog.data.gov/dataset/dwh-nrda-collected-dead-birds. 
[5] 	“Laughing Gull Identification, All About Birds, Cornell Lab of Ornithology,” www.allaboutbirds.org. Accessed: Dec. 06, 2026. [Online]. Available: https://www.allaboutbirds.org/guide/Laughing_Gull/id. 
[6] 	“Osprey Overview, All About Birds, Cornell Lab of Ornithology,” Allaboutbirds.org. Accessed: Dec. 06, 2026. [Online]. Available: https://www.allaboutbirds.org/guide/Osprey/overview. 

