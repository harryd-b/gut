"""Additional momentum check outside the first-momentum comparison."""
from phase272ladder import ladder,header,save
save('higher',header,list(ladder(4,[2]))+list(ladder(5,[2])))
