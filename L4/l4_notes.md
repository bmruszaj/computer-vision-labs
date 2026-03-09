czesc1
Roi wybrac (mniejszy obszar)
HSV chyba najlepiej 
projektowac pipeline dla malej na pcozatek
po binaryzacji trzeba wyczyscic i kropki i złaczone larwy. Nie musimy ich rozcinać - nawet w pracy tego nie robili
wizualizacje przygotowane mają być np obwódki dookoła robaków, co zrobić jak z roboaka cos wystaje
zawsze powinien być bounding box i kontur
szkieletowanie

jak polcziyc dlugosc:
najpierw znalezć krańce - mają one jednego sąsiada
jak znalezc punkty które mają sąsiada
wykonac konwolucje


w pewnym momencie trzeba przerwac prace nad lista
mozna zapisac ile to zajelo

warto przeczytac literature załączona
bo nie trzeba od zera algorytmow pisac


np klasyfikacja kształtu moze byc trudna

nie trzeba kazdego jednego błędu niwelowac np nie wykryto ciemnego ziomka ale zrobic tak zeby bylo widac w ktorym momencie sie popsulo



czesc2
trzeba najpierw detekcje krawedzi, i kalibrujemy tak zeby wykrywalo co nas interesuje
uruchomienie gotowcow z open cv i kalibracja params

byc moze trzeba bedzie cos pokombinowac np dostaniemy dwie linie a linia stolu ma byc pojedyncza lub kółko będzie wykryte tam gdzie miejsce na piłeczke w rogu


nie robimy grid search dla 5 params ale pokazac przykladowe wyniki rozumowania dlaczego jakis param wybralismy
i z bledami to samo nie trzeba wszystkiego eliminowac ale pokazac ze rozumiemy gdzie sa bledy i jak mozna by je poprawic