# A Simple Algorithm for Finding Images in E-books

_November 9, 2012_  
_Labels: Mathematica, Method_  
Originally published at `https://williamjturkel.wordpress.com/2012/11/09/a-simple-algorithm-for-finding-images-in-e-books/`

![](../images/20121109-a-simple-algorithm-for-finding-images-in-e-books-1.jpg)[^1]

In September, Tim Hitchcock[^2] and I had a chance to meet with Adam Farquhar at the British Library[^3] to talk about potential collaborative research projects. Adam suggested that we might do something with a collection of about 25,000 E-books. Although I haven’t had much time yet to work with the sources, one of the things that I am interested in is using techniques from image processing and computer vision to supplement text mining. As an initial project, I decided to see if I could find a way to automatically extract images from the collection.

My first thought was that I might be able to identify text based on its horizontal and vertical correlation. Parts of the image that were not text would then be whitespace, illustration or marginalia. (One way to do this in *Mathematica* is to use the ImageCooccurence[^4] function). As I was trying to figure out the details, however, I realized that a much simpler approach might work. Since the method seems promising I decided to share it so that other people might get some use out of it (or suggest improvements).

In a British Library E-book, each page has a JPEG page image and an associated ALTO (XML)[^5] file which contains the OCRed text. The basic idea is to compare the JPEG image file size with the ALTO file size for the same page. Pages that have a lot of text (and no images) should have large ALTO files relative to the size of the JPEG. Pages with an image but little or no text should have a large JPEG relative to the size of the ALTO file. Blank pages should have relatively small JPEG and ALTO files.

The graph below shows the results for an E-book chosen at random from the sample. Textual pages cluster, pages with images tend to cluster, and blank pages (and covers) fall out along one axis because they have no text at all. We can use more sophisticated image processing and machine learning to further subdivide images and extract them once they are located, but this seems pretty good for a first pass.

![](../images/20121109-a-simple-algorithm-for-finding-images-in-e-books-2.jpg)

---

Previous: [Connecting Phidgets to Mathematica on Mac OS X with J/Link](20111228-connecting-phidgets-to-mathematica-on-mac-os-x-with-jlink.md)  
Next: [Basic Text Analysis in Mathematica](20121119-basic-text-analysis-in-mathematica.md)  
[Back to the blog archive](../README.md)

[^1]: `http://www.flickr.com/photos/perpetualplum/3995211331/`
[^2]: `http://historyonics.blogspot.ca/`
[^3]: `http://www.bl.uk/`
[^4]: `http://reference.wolfram.com/mathematica/ref/ImageCooccurrence.html`
[^5]: `http://en.wikipedia.org/wiki/ALTO_(XML)`
