# ENGR-315-Project-Avian-Analyzers-

Samantha Stegall, Flint Gashaw, Jillian Davis 
Dr. M. Ceylan Morgul
ENGR 315 Computational Methods in Engineering

Project Title: Bird Insights from the Deepwater Horizon Oil Spill
Team Name: Avian Analyzers 

Objective and Motivation: 
Our group decided to analyze a dataset that recorded the number of dead birds collected by a Natural Resource Damage Assessment group (NRDA) after the Deepwater Horizon (DWH) oil spill. Birds are an important part of any ecosystem for a number of reasons, such as dispersing seeds, controlling pest populations, and pollinating plants. When a catastrophic human error such as an oil spill occurs, it is important to analyze how it affects the environment short- and long-term. Our group cares about the environment and would like to see how an oil spill quantitatively affects the ecosystem, specifically the birds. Additionally, engineers should know how errors in design (such as oil rigs) affect the surrounding environment. Most of the data collected was meant to be utilized as part of the avian injury quantification reports, recording information such as the number of birds collected, decomposition of the birds, location of collection, species, and much more. Most of the information that will likely be used for this analysis could be the date and location of collection, collector and collection group, species of bird, and position of the bird.
Dataset: Department of the Interior - DWH NRDA Collected Dead Birds (https://catalog.data.gov/dataset/dwh-nrda-collected-dead-birds?from_hint=eyJxIjoiYmlyZHMiLCJzb3J0IjoicmVsZXZhbmNlIn0%3D) 

Question 1: How did the number of land birds vs. pelagic birds collected change over time? 
Using the data collected, this question could show the long-term effects of oil spills on land and sea birds and how long it takes to fully clean up an oil spill. The data would first need to count the number of each bird group collected on each day because currently the data shows every bird collected. Using a two sample t-test, the list can be used to compare the amount of birds of each group collected at the beginning of the datasheet to the end of the collection period. 

Question 2: What area were the rail birds and raptor birds scavenged the most? 
This question uses the extrapolation area, scavenging of the birds, and bird groups. This looks at the effect of the oil spill on the small birds and larger, predatory birds in each respective area. Answering this question will require a chi-square test of independence to determine if the area each bird group is collected is related to the scavenging level. 

Question 3: What species within each bird group was collected the most? 
By looking at the species and bird group, we can see which species were affected the most by the oil spill. This question would be answered by counting the number of each species within each group, then comparing those totals to find the maximum number of species within each group. For just the land bird group, either the northern cardinal or pesserine could have been collected the most. 


Implementation Details:

Question 1: How did the number of land birds vs. pelagic birds collected change over time?
The data from the number of land birds and pelagic birds over time will help our analysis because it will allow us to see how the collected birds changed over the time period they were collected. We found this by using Panda functions to sort the .csv file by column name and creating separate columns for each bird group and counting the number of birds collected each day. Then a two-sample t-test was used to compare the average number of birds collected throughout the collection period. For the t-test, the null hypothesis states that there is no significant difference in the amount of land vs. pelagic birds collected each month. The alternative hypothesis is that there is a significant difference in the number of each bird type collected each month. If the p value for either test is lower than 0.05, then the null hypothesis is rejected and the alternative hypothesis is accepted. Python packages scipy, numpy, and matplotlib were imported for analysis. A plot comparing the number of land vs pelagic birds over time was created to visually show how the number of each bird group collected changes over time. 

Question 2: What area were the rail birds and raptor birds scavenged the most? 
Using `pandas`, records were filtered for `rail` and `raptor` classifications within `BirdGroup` and grouped by `Extrapolation Area` to evaluate scavenging counts across geographic zones. Then we used a goodness of fit Chi-Square test to determine the difference more specifically between both raptor and rail. Two bar charts were made each showing a specific zone and what decomposition stage each bird was in, the first bar chart shows rail whereas the second shows raptor collections. There was significant collection within the rail bird((0.0051)p<0.05) which rejected the null hypothesis group rather than raptor birds ((0.3929)p>0.05) who failed to reject the null hypothesis. 

Question 3: What species within each bird group was collected the most? 
This is probably the simplest question to solve, as we used pandas to count the number of each species collected within each bird group, then compared each to find the species with the highest bird count. Unidentified entries were excluded. A histogram was made showing the number of the highest bird found within each bird group. 


Results:

Question 1: How did the number of land birds vs. pelagic birds collected change over time?
Figure 1: Land Birds vs Pelagic birds over time
<img width="1280" height="616" alt="Figure_1 bird graph" src="https://github.com/user-attachments/assets/9b8338d0-c12f-4925-af1e-bfeab6599a23" />

Land Birds: t = 0.8353, p = 0.4454
Pelagic Birds: t = 1.8611, p = 0.1495
Since both p values are higher than 0.05, the null hypothesis is rejected. There is no evidence that there is a meaningful statistical difference in the amount of land and pelagic birds collected per month. The oil spill killed birds at relatively the same rate. The t values have a difference of 1.0258 mostly due to the 2-3 months where pelagic birds were collected more, as seen in the plot. 

Question 2: What area were the rail and raptor birds scavenged the most? 

Figure 2: Scavenging levels Across Extrapolation Areas- Raptors Birds
<img width="1280" height="616" alt="Figure_2" src="https://github.com/user-attachments/assets/700fcf99-0bac-434e-9f3f-e8ec6bb8852d" />

Figure 3: Scavenging levels Across Extrapolation Areas- Rail Birds
<img width="1280" height="616" alt="Figure_3" src="https://github.com/user-attachments/assets/41fee09d-caf6-436e-8e52-c9590a7824ca" />

Rail Birds: 
Chi-square: 125.7643
P-value: 0.0051
Degrees of freedom: 88
Reject null hypothesis

Raptor Birds: 
Chi-square: 25.2381
P-value: 0.3929
Degrees of freedom: 24
Fail to reject null hypothesis

The rail bird group had a p-value less than the level of significance, so the null hypothesis is rejected, and the alternative hypothesis is accepted. The area the rail birds were collected related to the level of scavenging, which can be seen in Figure 3. In general, rail birds were scavenged more near the coasts. A lot of animals scavenge for food near coasts and rails are a prey bird, so logically this solution makes sense. 
The raptor bird group had a p-value greater than the level of significance, so it fails to reject the null hypothesis. the area where raptors birds were collected did not relate to the level of scavenging. There were far less raptor birds collected in this assessment, and they are predators, so it makes sense that the scavenging level was unrelated to the area these birds were found. 
The relation is where scavenging took place, so for rail birds who feed on coastal line sustenance they had a much larger hit from the oil spill as they were ingesting spilt oil compared to raptor birds. 


Question 3: What species within each bird group was collected the most?
Figure 4: Table of Highest Collected Species in Each Bird Groups 
<img width="166" height="180" alt="bird table" src="https://github.com/user-attachments/assets/21371a5b-2885-4c50-9a66-1b0d53ed830e" />
             
Figure 5: Bar graph of Highest Collected Species in Each Bird Groups 
<img width="1280" height="616" alt="Figure_5" src="https://github.com/user-attachments/assets/4f9bc936-2129-49f1-a433-2558c68bf765" />

The data is displayed in both a table and bar graph. The most collected bird in total was the Laughing Gull in the Gull group, and the least was the Osprey in the Raptor group. These results make sense since Laughing Gulls are coastal birds that are opportunistic omnivores, meaning they eat anything they can find [5]. They’re more likely to eat other dead animals affected by the oil spill, leading to them becoming sick and spreading more oil contamination in their species. Raptors on the other hand, specifically Osprey, eat live fish [6]. While some fish would experience the effects of the oil spill, the remaining fish who survived might not have been as affected so Ospreys diets weren’t contaminated the same way other bird groups were. 


References: 
[1] 	“BP Deepwater Horizon gulf oil spill spreads from Louisiana to the beaches of Alabama and Florida,” The Telegraph. Accessed: Dec. 06, 2026. [Online]. Available: https://www.telegraph.co.uk/news/earth/earthpicturegalleries/7810862/BP-Deepwater-Horizon-gulf-oil-spill-spreads-from-Louisiana-to-the-beaches-of-Alabama-and-Florida.html?image=4. 
[2] 	Jack Brook, “15 Years After Deepwater Horizon Oil Spill, Lawsuits Stall and Restoration Is Incomplete,” Boston Herald. Accessed: Dec. 06, 2026. [Online]. Available: https://www.bostonherald.com/2025/04/21/deepwater-horizon-anniversary/. 
[3] 	R. Pallardy, “Deepwater Horizon Oil Spill,” Encyclopaedia Britannica. Britannica, Oct. 23, 2024. Accessed: Dec. 06, 2026. [Online]. Available: https://www.britannica.com/event/Deepwater-Horizon-oil-spill. 
[4] 	T. Sutherland, “DWH NRDA Collected Dead Birds,” Data.gov. Accessed: Dec. 06, 2026. [Online]. Available: http://catalog.data.gov/dataset/dwh-nrda-collected-dead-birds. 
[5] 	“Laughing Gull Identification, All About Birds, Cornell Lab of Ornithology,” www.allaboutbirds.org. Accessed: Dec. 06, 2026. [Online]. Available: https://www.allaboutbirds.org/guide/Laughing_Gull/id. 
[6] 	“Osprey Overview, All About Birds, Cornell Lab of Ornithology,” Allaboutbirds.org. Accessed: Dec. 06, 2026. [Online]. Available: https://www.allaboutbirds.org/guide/Osprey/overview. 

