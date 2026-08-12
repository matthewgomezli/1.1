import numpy as np

#vehicle data

#totalmass (kg)
m_total =
#unsprung mass (kg)
m_sprung =
#sprung mass (kg)
m_unsprung =


#front arb min stiffness (nm/d)
#farbmin =
#front arb max stiffness (nm/d)
#farbmax =


#front arb stiffness (nm/d)
farb =
#rear arb min stiffness (nm/d)
rarbmin =
#rear arb max stiffness (nm/d)
rarbmax =

#front axle roll stiffness (nm/d)
fstiff = 
#rear axle roll stiffness (nm/d)
rstiff = 


#rear axle to cg (m)
r_cg = 
#front axle to cg (m)
f_cg = 
#cg height (m)
cg_H = 
#unsprung cg height (m)
cg_unsprung_H =
#sprung cg height (m)
cg_sprung_H = 
#trackwidth (m)
t = 

#---------------------derived vehicle data------------------------
#front max axle roll stiffness (nm/d)
#kFmax = fstiff + farbmax
#front min axle roll stiffness (nm/d)
#kFmin = fstiff + farbmin



#wheelbase
l = r_cg + f_cg
#front axle roll stiffness (nm/d)
kF = fstiff + farb
#rear max axle roll stiffness (nm/d)
kRmax = rstiff + rarbmax
#rear min axle roll stiffness (nm/d)
kRmin = rstiff + rarbmin
#roll stiffness distribution min (lamda)
min_distribution = kF/(kF+kRmin)
#roll stiffness distribution max (lamda)
max_distribution = kF/(kF+kRmax)