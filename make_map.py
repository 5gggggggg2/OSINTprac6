import folium

gps_points = [
    ('IMG_4364 — GPS (07.09)', 55.595494, 37.601617, 'red'),
    ('IMG_4750 — GPS (08.10)', 55.756969, 37.688450, 'red'),
    ('IMG_5401 — GPS (05.12)', 55.645706, 37.757861, 'red'),
]
visual_points = [
    ('IMG_5401 — визуальная гипотеза: парк 850-летия Москвы', 55.646357, 37.756599, 'blue'),
]

m = folium.Map(location=[55.67, 37.72], zoom_start=10)
for name, lat, lon, color in gps_points + visual_points:
    folium.Marker([lat, lon], popup=name,
                  icon=folium.Icon(color=color)).add_to(m)

m.save('test_data/map.html')
print('Карта сохранена: test_data/map.html')
