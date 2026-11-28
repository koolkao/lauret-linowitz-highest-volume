# GAP cross-check of Proposition 6.4: all groups of order <= 66 with a fixed-point-free complex irreducible
# (a rep is free iff every constituent is, so this is exactly "acts freely and orthogonally on some sphere":
#  a free complex rep gives a free real one by realification). chi is free iff for all g <> 1:
#  (1/o(g)) * Sum_k chi(g^k) = 0 (multiplicity of eigenvalue 1 of rho(g)).
BindGlobal("IsFreeChar", function(G,chi)
  local cc, c, g, o;
  for c in ConjugacyClasses(G) do
    g:=Representative(c); o:=Order(g);
    if o>1 and Sum([0..o-1], k->(g^k)^chi)<>0 then return false; fi;
  od;
  return true;
end);
for N in [2..66] do
  for i in [1..NrSmallGroups(N)] do
    G:=SmallGroup(N,i);
    if IsCyclic(G) then continue; fi;
    if ForAny(Irr(G), chi->IsFreeChar(G,chi)) then
      os:=Collected(List(Elements(G),Order));
      Print(N," ",i," ",StructureDescription(G)," orders=",os,"\n");
    fi;
  od;
od;

# number of free complex irreducibles (degrees) for the three groups treated by hand in Theorem D
for p in [[24,3],[48,18],[48,28]] do
  G:=SmallGroup(p[1],p[2]); fr:=Filtered(Irr(G), chi->IsFreeChar(G,chi));
  Print(p," ",StructureDescription(G)," free irreducibles: degrees ",List(fr,c->c[1]),
        " real-valued: ",List(fr,c->ForAll(c,x->x=ComplexConjugate(x))),"\n");
od;
QUIT;
