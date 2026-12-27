import os

TEXT = """Deposit Itemised. Sold to: Small landlords returning a tenant's deposit. Price: $8 per flat; check it before you send it.
The page: Deposit Itemised / For small landlords returning a tenant's deposit. / $8 per flat. Check it before you send it. / Example list, invented to show the work: / Kitchen…
The Visitor, 72 out of 100: Good list, but I still don't know what I get back for my eight dollars. Show me the final three numbers, filled in.
The page now: Deposit Itemised / For small landlords returning a tenant's deposit. / $8 per flat. Check it before you send it. / Example list, invented to show the work: / Kitchen wall, scuff by the door — wear, no charge / Bedroom carpet, burn mark by the window — damage, cleaning quoted separately / Bathroom seal, black mould — landlord's repair, no charge / No customer is quoted here. That is the shape of…
The Visitor, 85 out of 100, it stays: Three numbers filled in, and a day to get them back. Fair enough, I would send one flat and see."""

assert 1 <= len(TEXT) <= 1000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
