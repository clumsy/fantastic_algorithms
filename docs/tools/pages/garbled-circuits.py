import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two people would like to know whether they like each other. If only one of
them does, the other should never find out. What they need is the answer to
"you <em>and</em> I?", and not a word more. Who could they ask? Nobody. They can
work it out between them.</p>
<p>This post describes how two parties can compute a function of their private inputs so that each learns the
result and nothing else: Andrew Yao's garbled circuits, with oblivious transfer to hand over the inputs. Yao's
own example, from 1982, is two millionaires who want to know who is richer without saying how rich they are.
The same method compares bids, matches records, or evaluates a model on someone's data without either side
showing its half.</p>
<p>One party turns the function into a Boolean circuit and encrypts it gate by gate; the other
runs the encrypted circuit on encrypted inputs and reads only the final output.</p>
<p>I like it because it computes
any function at all on hidden inputs with nothing more than a hash function and one public-key exchange per input
bit.</p>

<h3 id="garbling-a-gate">Garbling a Gate</h3>
<p>The garbler picks, for every wire of the circuit, two random 128-bit <em>labels</em>, one standing for $0$ and
one for $1$. A gate's truth table is replaced by four encrypted rows: for each pair of input values $(a, b)$, the
row encrypts the label of the output value $g(a, b)$ under the labels for $a$ and $b$, here by XOR with
$H(L_a, L_b, \text{gate})$. The evaluator, holding one label for each input wire, can open exactly one row and so
learns one label for the output wire, without knowing whether it means $0$ or $1$:</p>
<img src="img/gate.svg" alt="left: the truth table of an AND gate; right: the garbled table, four rows each holding an output label encrypted under two input labels, such as E of A1, B0 giving C0, in shuffled order" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The rows must not reveal their meaning by their position, so they are shuffled. To let the evaluator find its
row without trying all four, each label's last bit is a random <em>pointer</em>, opposite for the two labels of a
wire, and the rows are stored in the order of the pointers: the pointers of the labels it holds name the row to open.
Gate by gate the evaluator walks through the circuit holding one label per wire. For the outputs, the garbler
publishes which pointer means $0$, so only the final values become readable.</p>

<h3 id="oblivious-transfer">Oblivious Transfer</h3>
<p>The garbler sends the labels for its own input bits directly; they are random strings, so they reveal nothing.
The evaluator's input bits are the problem. It needs the label for each of its bits, the garbler must not learn the
bit, and the evaluator must not get the other label, which would let it compute the function on other inputs.
A 1-out-of-2 <em>oblivious transfer</em> does exactly this.</p>
<p>In Chou and Orlandi's version the garbler sends
$A = g^a$; the evaluator with bit $b$ answers $B = g^k$ for $b = 0$ or $B = A g^k$ for $b = 1$, which look the same;
the garbler encrypts the two labels under $H(B^a)$ and $H((B/A)^a)$, and the evaluator can compute only $H(A^k)$,
the key for its choice. It is <a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a> in which the
receiver secretly decides which of two keys it shares.</p>

<h3 id="what-it-costs">What It Costs</h3>
<p>A circuit of $G$ gates needs $4G$ encrypted rows and one hash per gate for the evaluator. The demo's comparator
has $29$ gates for 8 bits and $61$ for 16; the 16-bit adder has $77$. Real systems shrink this a great deal: Free-XOR makes XOR gates
cost nothing by giving every wire's two labels the same secret difference, and the half-gates technique brings
AND gates to two rows. Oblivious transfer extension produces millions of transfers from about $128$ public-key ones,
so the per-bit cost is a few hashes.</p>
<p>This is enough to compare two genomes or evaluate AES on secret keys in
seconds. The version here protects against parties who follow the protocol but try to learn more from what they
see; against a garbler who might build the wrong circuit, protocols check several garbled copies or add
authentication.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>garble(circuit) {
  for each wire w: L[w][0], L[w][1] <- random labels with opposite pointer bits
  for each gate g with inputs a, b and output o, for va, vb in {0, 1} {
    row <- pointer(L[a][va]), pointer(L[b][vb])
    T[g][row] <- L[o][g(va, vb)] XOR H(L[a][va], L[b][vb], g)
  }
  publish T and the pointer bit of L[out][0] for every output
}

evaluate(T, input labels) {
  for each gate g: L[o] <- T[g][pointer(L[a]), pointer(L[b])] XOR H(L[a], L[b], g)
  return pointer(L[out]) XOR published bit, for every output
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Alice garbles a 16-bit comparator or adder and Bob evaluates it. Type their two numbers: the demo runs the
whole protocol, one oblivious transfer per bit of Bob's number, and shows what each side sends and the result
Bob reads.</p>
'''
demo_js = ESC + r'''

function yaRun() {
    const a = Number(document.getElementById('yaa').value), b = Number(document.getElementById('yab').value), kind = document.getElementById('yak').value, out = document.getElementById('yaout');
    if (![a, b].every(x => Number.isInteger(x) && x >= 0 && x < 65536)) { out.textContent = 'Use whole numbers from 0 to 65,535.'; return; }
    const c = kind === 'gt' ? greaterThan(16) : adder(16), t0 = performance.now(), run = yao(c, toBits(a, 16), toBits(b, 16)), ms = performance.now() - t0;
    const hx = l => [...l].map(v => v.toString(16).padStart(2, '0')).join('').slice(0, 12) + '…';
    out.innerHTML = [
        'Alice garbles ' + c.gates.length + ' gates into ' + run.tableBytes.toLocaleString('en-US') + ' bytes of encrypted rows and sends her 16 input labels, e.g. ' + hx(run.inputLabels[0]) + ', ' + hx(run.inputLabels[1]) + '.',
        'Bob gets the labels for his 16 bits by ' + 16 + ' oblivious transfers (' + run.otMessages + ' messages); Alice cannot tell which label he took.',
        'Bob opens one row per gate, ' + run.rowsOpened + ' rows, and reads ' + (kind === 'gt' ? (run.out[0] ? 'Alice\'s number is larger' : 'Alice\'s number is not larger') : 'the sum ' + fromBits(run.out)) + '. (' + ms.toFixed(0) + ' ms)'
    ].map(escapeHtml).join('<br/>');
}
'''
demo_html = r'''
<div id="demo">
  Alice <input id="yaa" value="52000" size="8"/> Bob <input id="yab" value="48500" size="8"/>
  <select id="yak" onchange="yaRun()"><option value="gt">is Alice's larger?</option><option value="add">their sum</option></select>
  <button onClick="yaRun()">Run the protocol</button>
  <p id="yaout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1982.38">Protocols for Secure Computations</a> - Yao (1982), FOCS: the millionaires\' problem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1986.25">How to Generate and Exchange Secrets</a> - Yao (1986), FOCS: garbled circuits.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-319-22174-8_3">The Simplest Protocol for Oblivious Transfer</a> - Chou and Orlandi (2015), LATINCRYPT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-662-46803-6_8">Two Halves Make a Whole: Reducing Data Transfer in Garbled Circuits Using Half Gates</a> - Zahur, Rosulek and Evans (2015), EUROCRYPT.</li>',
]
page('garbled-circuits/index.html', 'Garbled Circuits and Oblivious Transfer', body, 'cores/garbled-circuits.js', demo_js, demo_html, 'yaRun();', further)
