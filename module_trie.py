import angle
def mainversnous(liste_angle):
     
     for k in range(0,len(angle)):
           if -70<=angle[k][2]<=-60 :
               return True 
     return False

def acceleration(ecart_egale_acceleration,liste_coor): #existe ou non une acceleration
     for k in range(1,len(L)):
           if abs(angle[k][2]-angle[k-1][2])>=ecart_egale_acceleration or abs(angle[k][1]-angle[k-1][1])>=ecart_egale_acceleration or abs(angle[k][0]-angle[k-1[0]])>=ecart_egale_acceleration:
                   return True
	return False
     



def LaBonneLettre (nbr_clef_pareil,tuple(liste),liste_angle):
        lettre = None
	if nbr_clef_pareil == 2 :
		if tuple(liste) == tuple([1,1,0,0,1,0,1]) 
		        if mainversnous(liste_angle) == True :
		                lettre = "N"
		        else : 
		                lettre = "U"
	         elif tuple(liste) == tuple([0,0,0,0,1,0,1]) :
	         	 
	         	 if mainversnous(liste_angle) == True :
		                lettre = "M"
		         else : 
		                lettre = "B"
	         elif tuple(liste) == tuple([0,1,1,1,1,0,1]) :
	         	 
	         	 if acceleration(60,liste_angle) == True :
	         	 
		                lettre = "J"
		         else : 
		                lettre = "I"
		
	
	elif nbr_clef_pareil == 3 : 
		if mainversnous(liste_angle) == False :
			lettre = "V"
		else:
			if acceleration(60,liste_angle) == True :
	         	 
		                lettre = "P"
		        else : 
		                lettre = "K"
		     


