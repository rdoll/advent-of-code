# 2026 Day 04

## Part One

See [README.md](README.md)

## Part Two

https://adventofcode.com/2026/day/4#part2

<article class="day-desc"><h2 id="part2">--- Part Two ---</h2><p>You give the Elves the barcode printer instructions, but there seems to have been a miscommunication. That document they gave you wasn't a list of barcodes - it was <em>one barcode</em>. They aren't sure how all the random newlines got in there.</p>
<p>Start by removing all of the newlines in your document; this will leave you with the actual, very long barcode that needs reprinting. For example, suppose you were originally given this document:</p>
<pre><code>rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
</code></pre>
<p>Removing the extra whitespace leaves you with this long barcode:</p>
<pre><code>rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r</code></pre>
<p>You still need to find the shortest sequence of instructions which causes the printer to eventually produce the barcode. In this example, this requires a minimum of <code><em>16</em></code> instructions, such as <code>rrovbrgogryybvro</code>.</p>
<p><em>What is the fewest number of instructions required to reprint the single giant barcode?</em></p>
</article>

### My Solution

* My input was [input.txt](input.txt)
* I wrote [part2.py](part2.py)
* My [part2-output.txt](part2-output.txt) was correct
