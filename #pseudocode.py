#input
budget: 400
#previous months over or under budget
previousmonth:(
august:no,
july:no,
june:no,
may:yes,
april:yes)

#amountspent
food: amount: float input 
games: amount: float input 
gas: amount: float input 
misc: float input 

#calculations
ThisMonth: gas + food + games + misc
overbudgetamount: budget - ThisMonth

Lastbudgetmonth: for yes in previousmonth print x
def overbudgetwarning( print "WARNING OVER BUDGET. Budget exceeded by: + str overbudgetamount")

#output
if ThisMonth > budget overbudgetwarning()
if ThisMonth < budget Print "in budget by" str overbudgetamount
Print "the last month budget was hit was in" + Lastbudgetmonth
