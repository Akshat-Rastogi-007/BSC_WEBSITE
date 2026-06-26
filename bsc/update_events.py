import os
import re

events_dir = 'events'
if not os.path.exists(events_dir):
    print("Events directory not found!")
    exit(1)

html_cards = []
galleries_js = "  const eventGalleries = {\n"

# We will look for folders inside events/
folders = [f for f in os.listdir(events_dir) if os.path.isdir(os.path.join(events_dir, f))]

# We also want to alternate the visual style for events (first large, second small and offset)
for i, folder in enumerate(sorted(folders)):
    folder_path = os.path.join(events_dir, folder)
    
    # Strip " event" from the end for the display title if it's there
    title = folder
    if title.lower().endswith(" event"):
        title = title[:-6]
        
    # Get images
    images = [f for f in os.listdir(folder_path) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
    images = sorted(images)
    
    if not images:
        continue
        
    thumb = f"events/{folder}/{images[0]}"
    
    # Escape quotes for JS and HTML
    safe_key = folder.replace("'", "\\'")
    safe_title = title.replace("'", "&#39;")
    
    # Generate HTML
    # We will make every even-indexed item normal, and odd-indexed item small and offset
    offset_class = " event-card--offset event-card--small" if i % 2 != 0 else ""
    delay = (i % 2) + 1
    
    html_cards.append(f"""
        <div class="event-card{offset_class} reveal reveal-delay-{delay}" data-event="{safe_key}">
          <div class="event-card-image">
            <img src="{thumb}" alt="{safe_title}" loading="lazy">
          </div>
          <div class="event-card-body">
            <p class="event-card-date">2024</p>
            <h3 class="event-card-title">{safe_title}</h3>
          </div>
        </div>""")
        
    # Generate JS gallery entry
    js_images = ", ".join([f'"{img}"' for img in images])
    galleries_js += f'    "{safe_key}": {{\n      title: "{safe_title}",\n      images: [{js_images}]\n    }},\n'

galleries_js += "  };"
html_content = "".join(html_cards)

# Now inject into index.html
with open("index.html", "r") as f:
    html = f.read()

# Replace the content inside <div class="events-grid"> ... </div>
import re
new_html = re.sub(
    r'(<div class="events-grid">)(.*?)(      </div>\n    </section>)',
    rf'\1\n{html_content}\n\3',
    html,
    flags=re.DOTALL
)

with open("index.html", "w") as f:
    f.write(new_html)

# Now inject into script.js
with open("script.js", "r") as f:
    script = f.read()

new_script = re.sub(
    r'const eventGalleries = \{.*?\};',
    galleries_js,
    script,
    flags=re.DOTALL
)

# Also update script.js image path to use the root 'events/' folder instead of 'images/events/'
new_script = new_script.replace('images/events/${currentEventFolder}', 'events/${currentEventFolder}')
new_script = new_script.replace('images/events/${currentGallery', 'events/${currentGallery')

with open("script.js", "w") as f:
    f.write(new_script)

print("Events successfully generated!")
