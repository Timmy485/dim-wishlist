# dim-wishlist

Strict DIM wishlist: only weapon rolls that community curators tagged as god rolls (PvE and PvP), plus my own overrides.

- `strict-godrolls.txt`: the wishlist DIM reads
- `build_wishlist.py`: rebuilds it from the community voltron list
- `overrides.txt`: my own keeps (`dimwishlist:item=HASH&perks=...`) and trash (`item=-HASH`)

DIM link (Settings > Wish List):
https://raw.githubusercontent.com/Timmy485/dim-wishlist/main/strict-godrolls.txt

Rebuild:
```
curl -sSLo voltron.txt https://raw.githubusercontent.com/48klocs/dim-wish-list-sources/master/voltron.txt
python build_wishlist.py voltron.txt overrides.txt > strict-godrolls.txt
```
