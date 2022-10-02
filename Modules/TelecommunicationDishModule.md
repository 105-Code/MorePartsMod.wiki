# Telecommunication Dish Module
  
## Description
This module is used for the ARPANET function. It will block your rocket if the module is not connected to the ARPANET network. 
  
## Implementation Requirements
In this section I will explain what module you need to implement in your part for a correct operation.
  
### Variables Module
It is necessary to add a couple of variables for a correct operation. The following table will show the variables you need.
  
| Variable     | Save | Type   | Description                           |
| ------------ | ---- | ------ | ------------------------------------- |
| flow_rate    | [x]  | Double | It is used to control resource drain. |
| state        | [ ]  | Double | It is used to handle animations.      |
| target_state | [ ]  | Double | It is used to handle animations.      |
| isOn         | [x]  | Bool   | Save if the antenna is on or off      |
  
### Flow Module
Telecommunication Module needs to implement electricity from Electricity Part Pack.   

![flow-module](../Images/Modules/telecom-flow-module.png)  
  
## Part Component
In the part component it is necessary to add an empty OnParts.  

![flow-module](../Images/Modules/telecom-part-compoennt.png)    
