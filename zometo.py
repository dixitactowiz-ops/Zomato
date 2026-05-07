import json
from urllib.parse import urljoin

finaldata =[]

with open ("zometo.json","r",encoding="utf-8") as f:
    data = json.load(f)

info = data.get("page_data").get("sections")
fsi = data.get("page_data").get("order")
cat = data.get("page_data").get("order")

# print(info) 

base_url = "https://www.zomato.com/"
re_id = info.get("SECTION_BASIC_INFO").get("res_id")
re_name = info.get("SECTION_BASIC_INFO").get("res_id")
rUrl= info.get("SECTION_BASIC_INFO").get("resUrl")
reUrl = urljoin(base_url,rUrl)
contact = info.get("SECTION_RES_CONTACT").get("phoneDetails").get("phoneStr")

fsilis = fsi.get("menuList").get("fssaiInfo").get("text")

add ={
    "full_address" : info.get("SECTION_RES_CONTACT").get("address"),
    "region":info.get("SECTION_RES_CONTACT").get("country_name"),
    "city":info.get("SECTION_RES_CONTACT").get("city_name"),
    "pincode":info.get("SECTION_RES_CONTACT").get("zipcode")
}
cuse =[]

for i in info.get("SECTION_RES_HEADER_DETAILS").get("CUISINES"):
    cuse.append({
        "name": i.get("name"),
        "Url":i.get("url")

    })


timinig =[]
days=["mon","tue","wen","the","fri","sat","sun"]
time = info.get("SECTION_BASIC_INFO").get("timing").get("customised_timings").get("opening_hours")[0].get("timing")
open_time, close_time = time.split("–")
for day in days:
    timinig.append({
        day: { "open": open_time, "close": close_time }
    })
# print(timinig)


menu_categories = []

menus = cat.get("menuList").get("menus")

for menu in menus:

    menu_data = menu.get("menu")

    category_name = menu_data.get("name")

    items_list = []

    for category in menu_data.get("categories"):

        category_data = category.get("category")

        for item in category_data.get("items"):

            item_data = item.get("item")

            dietary = item_data.get("dietary_slugs")

            is_veg = "veg" in dietary

            item_obj = {
                "item_id": item_data.get("id"),
                "item_name": item_data.get("name"),
                "item_slugs": item_data.get("tag_slugs", []),
                "item_url": "",
                "item_description": item_data.get("desc"),
                "item_price": None,
                "is_veg": is_veg
            }

            items_list.append(item_obj)

    menu_categories.append({
        "category_name": category_name,
        "items": items_list
    })


# print(menu_categories)
# print(cuse)

# print(add)
# print(re_id)


finaldata.append({
            "id" : re_id,
            "name" : re_name,
            "re_url" : reUrl,
            "contact":contact,
            "fssai_licence_number":fsilis,
            "address_info": add,
            "cuisines": cuse,
            "timings": timinig,
            "menu_categories": menu_categories
        })

# print(finaldata)

with open ("finaldata.json","w",encoding="utf-8") as f:
    json.dump(finaldata,f,indent=4, ensure_ascii=False)
