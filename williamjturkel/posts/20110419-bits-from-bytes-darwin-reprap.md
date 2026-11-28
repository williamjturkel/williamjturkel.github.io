# Bits from Bytes Darwin RepRap

_April 19, 2011_  
_Labels: Making_  
Originally published at `https://williamjturkel.wordpress.com/2011/04/19/bits-from-bytes-darwin-reprap/`

![](../images/20110419-bits-from-bytes-darwin-reprap-1.png)[^1]

This is a Darwin RepRap that was built by WJT from a kit from Bits from Bytes[^2]. It was started in May 2009, and first successfully printed on 27 November 2009. A heated bed was added in May 2010, built in the Czech Republic by Josef Prusa[^3].

**About This Build**

* Build: May 2009 – June 2009
* Tuning: June 2009 – December 2009
* First successful print: 27 November 2009
* Tuning with heated bed: May 2010

**Contents**

1. Image Gallery
2. Useful Links
3. Skeinforge Settings for Unheated Bed
4. Skeinforge Settings for Heated Bed

**Image Gallery**

![](../images/20110419-bits-from-bytes-darwin-reprap-2.png)[^4]

Go to the image gallery[^4] at Flickr.

**Useful Links**

* RepRap.org[^5]
* RepRap machine genealogy[^6]
* Bits from Bytes build information[^7]
* Bits from Bytes user forum[^8]
* Bits from Bytes blog[^9]
* Bits from Bytes RepRap v3
  * About the extruder[^10]
  * Extruder build video clips[^11]
  * Forum entry on new extruder parts[^12]
  * Skeinforge settings[^13]
  * Printing[^14]
  * More about printing[^15]
  * Diagnosing print problems[^16]
  * G code reference[^17]
* Useful pictures of other builds
  * Batist Leman[^18]
  * Unfold[^19]
  * Bogdan Kecman[^20]
  * Rapman electronics closeup[^21]
  * Rapman in use[^22]
* Required tools
  * Ball-end allen keys (1.5mm, 2.5mm, 4mm, 1/16″, 3/32″)
  * Metric wrenches (4mm, 5.5mm, 8mm, 13mm x 2)
* Specs
  * M8 threaded rod has 1.25mm pitch
  * Torque for tightening screws in acrylic plates 0.5-0.75 Nm / 4.4-6.6 in lbs / 0.3-0.55 ft lbs max

**Skeinforge Settings for Unheated Bed**

* Material: ABS from MakerBot.com
* Start with Rapman ABS default settings
* No extruder fan for any prints
* Smaller parts (less than 50mm on a side with raft)
  * Feed Rate 12 mm/s
  * Raft Temp 235 C
  * First Layer 230 C
  * Next Layers 240 C
  * Raft Margin 5 mm
  * Extrusion 270 (27 RPM)
* Medium parts
  * Feed Rate 8 mm/s
  * Raft Temp 233 C
  * First Layer 228 C
  * Next Layers 238 C
  * Raft Margin 10 mm
  * Extrusion 250 (25 RPM)

**Skeinforge Settings for Heated Bed**

* Test Raft
  * Started with 500 W power supply
  * Test raft breaks free when thermistor temp is 46 C (infrared temp around 62 C)
  * Test raft sticks when thermistor temp is 61-63 C (IR temp around 77-80 C)
  * Feed Rate 20.7 mm/s
  * Head Speed 4.0 mm/s
  * Raft Temp 235 C
  * Bed Target Temp 100 C
* Raftless Object
  * Still having problems getting a raftless object to stick to the bed (with kapton tape on aluminum). Current ratio of flow rate to feed rate is 17.86
  * Bed Temp 100 C
  * Feed Rate 28.0 mm/s
  * Flow Rate (Extrusion) 500 (50 RPM)
  * Temp of Raft 238
  * Temp of First Layer 238
  * Temp of Shape 238 C
  * Raft Base Layers 0
  * Raft Interface Layers 0
  * Things to Try Next…
    * Replace Power Supply with 750 W unit
    * Update Skeinforge
    * Increase temp a little bit (240 C?)
    * Increase feed rate while keeping flow:feed ratio the same or raising it slightly
    * Up flow rate to feed rate ratio a bit
    * Install Raftless[^23] plug in?

---

Previous: [Building MakerBot 00018](20110418-building-makerbot-00018.md)  
Next: [What is the New Manufactory?](20110503-what-is-the-new-manufactory.md)  
[Back to the blog archive](../README.md)

[^1]: `http://www.flickr.com/photos/41572320@N02/4769570874/`
[^2]: `http://www.bitsfrombytes.com`
[^3]: `http://prusadjs.cz/2010/01/heated-reprap-print-bed-mk2/`
[^4]: `http://www.flickr.com/photos/41572320@N02/sets/72157624289114917/`
[^5]: `http://reprap.org`
[^6]: `http://forums.reprap.org/read.php?1,13314`
[^7]: `http://www.bitsfrombytes.com/index.php?option=com_content&task=category&sectionid=10&id=22&Itemid=8`
[^8]: `http://www.bitsfrombytes.com/fora/user/index.php`
[^9]: `http://rapmanv3.blogspot.com/`
[^10]: `http://rapmanv3.blogspot.com/2009/05/extruder.html`
[^11]: `http://www.bitsfrombytes.com/index.php?option=com_content&view=article&id=82:extruder-build-manual-rapman-v300-video-clips&catid=22:version-3-rapman-build-info`
[^12]: `http://www.bitsfrombytes.com/fora/user/index.php?topic=108.0`
[^13]: `http://rapmanv3.blogspot.com/2009/05/skienforge-settings.html`
[^14]: `http://rapmanv3.blogspot.com/2009/05/printing.html`
[^15]: `http://rapmanv3.blogspot.com/2009/05/printing_08.html`
[^16]: `http://rapmanv3.blogspot.com/2009/05/print-problems.html`
[^17]: `http://rapmanv3.blogspot.com/2009/05/gcodes.html`
[^18]: `http://www.flickr.com/photos/batistleman/sets/72157616965045763/`
[^19]: `http://gallery.me.com/unfold#100047&view=grid&bgcolor=black&sel=2`
[^20]: `http://picasaweb.google.com/bogdan.kecman/RapMan?feat=directlink#`
[^21]: `http://www.rap-man.com/images/rapman-pcb-large.jpg`
[^22]: `http://www.rap-man.com/images/rapman-used-large.jpg`
[^23]: `http://pleasantsoftware.com/developer/3d/2009/12/05/raftless/`
