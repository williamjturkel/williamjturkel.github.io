# Start with a Backup and Versioning Strategy

_February 22, 2011_  
_Labels: Method_  
Originally published at `https://williamjturkel.wordpress.com/2011/02/22/backup-and-versioning/`

![http://upload.wikimedia.org/wikipedia/commons/3/32/Terrakottaarmén.jpg](../images/20110222-backup-and-versioning-1.png)[^1]

One advantage of working with digital resources is that they can be duplicated and stored more-or-less for free.  It is tempting to think of backup as a chore that can be deferred, but experience shows that if you try that you may end up putting it off until it is too late.  If you set up your backup system before doing anything else, you have more peace of mind, and you have more freedom to experiment with your process, because you can undo anything that isn’t working out.

For my ‘super-secret’ monograph[^2], I am using a number of different kinds of backup and version control, and my system is intentionally redundant.  First of all, since I am working on a Mac, I have Time Machine[^3] set up to copy all of my files to an external hard drive at regular intervals.  If I decide that I need an earlier copy of something, it is usually easiest to check there first.  I also have a script that automatically makes a bootable copy of my machine every night on a different external hard drive using SuperDuper[^4].  If my system dies, I want to be able to plug that drive into another Mac and boot up my working environment without any interruptions or any need to reinstall and customize software.  Occasionally I do want to reinstall software, so I also keep copies of all of the packages that I install in a separate directory (these are the .dmg files on the Mac).

So, if I lose a file, I’m covered.  If a software update breaks something that was working, I’m covered.  If my machine dies, I’m covered.  What happens if my house gets stepped on by Godzilla while I’m out for my daily walk?  (He goes for daily walks, too.)  That’s where offsite backups come in.  I’m using Jungle Disk[^5] to make daily copies of essential files in the cloud.  That system is automated so that I don’t have to think about it.  I am a pretty big fan of Jungle Disk… the entire NiCHE[^6] server got nuked once, and I was able to put a new copy of our site online in a few hours with no hassle.  I also use Dropbox[^7] regularly, to explicitly back up files, to synchronize things between my various computers, and to share document drafts and large data sets with collaborators in the UK.

Free and easy backup is just one advantage of an all-digital workflow; version control is another.  (If this is unfamiliar, see Julie Meloni’s “Gentle Introduction[^8]“).  I’m using Git[^9] to version my source code and GitHub[^10] to share it with other programmers.  I tend not to revert to earlier versions of my own prose, so I don’t use version control for writing, but it is certainly an option.  If you are not programming and are mostly happy with what you write, you can use your backup system as a kind of version control.

---

Previous: [On Operating in Stealth Mode](20110221-stealth-mode.md)  
Next: [Make Everything Digital](20110227-make-everything-digital.md)  
[Back to the blog archive](../README.md)

[^1]: `http://en.wikipedia.org/wiki/File:Terrakottaarmén.jpg`
[^2]: `http://williamjturkel.net/2011/02/21/stealth-mode/`
[^3]: `http://www.apple.com/macosx/what-is-macosx/time-machine.html`
[^4]: `http://www.shirt-pocket.com/SuperDuper/SuperDuperDescription.html`
[^5]: `https://www.jungledisk.com/`
[^6]: `http://niche-canada.org/`
[^7]: `http://www.dropbox.com/`
[^8]: `http://chronicle.com/blogs/profhacker/a-gentle-introduction-to-version-control/23064`
[^9]: `http://git-scm.com/`
[^10]: `https://github.com/`
