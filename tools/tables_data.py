# Reference tables shown as "... tables" widgets, one widget per entry in TABLES.
# Each widget has sets (picked from a menu), each set has groups, and each group has
# rows of (name, TeX). TeX is shown in display style. Shorthand in TeX strings:
#   @x @y @z  unit vectors x, y, z      @r @p  cylindrical rho, phi      @R @t  spherical R, theta
#   @n  unit normal
# tools/check_tables.py checks the formulas that can be checked numerically.
from tables_calc import CALC

def H(s):
    for k, v in (("@x", r"\hat{\mathbf{x}}"), ("@y", r"\hat{\mathbf{y}}"), ("@z", r"\hat{\mathbf{z}}"),
                 ("@r", r"\hat{\boldsymbol{\rho}}"), ("@p", r"\hat{\boldsymbol{\phi}}"), ("@R", r"\hat{\mathbf{R}}"),
                 ("@t", r"\hat{\boldsymbol{\theta}}"), ("@n", r"\hat{\mathbf{n}}")):
        s = s.replace(k, v)
    return s

TRIG = {
 "i": ["Trig values and identities", [
  ["Special angles", [
   ("0°", r"\sin 0 = 0,\quad \cos 0 = 1,\quad \tan 0 = 0"),
   ("30° = π/6", r"\sin 30^\circ = \tfrac12,\quad \cos 30^\circ = \tfrac{\sqrt3}{2},\quad \tan 30^\circ = \tfrac{1}{\sqrt3}"),
   ("45° = π/4", r"\sin 45^\circ = \cos 45^\circ = \tfrac{\sqrt2}{2},\quad \tan 45^\circ = 1"),
   ("60° = π/3", r"\sin 60^\circ = \tfrac{\sqrt3}{2},\quad \cos 60^\circ = \tfrac12,\quad \tan 60^\circ = \sqrt3"),
   ("90° = π/2", r"\sin 90^\circ = 1,\quad \cos 90^\circ = 0,\quad \tan 90^\circ\ \text{undefined}"),
   ("Degrees and radians", r"\theta_{\text{rad}} = \theta_{\text{deg}}\cdot\frac{\pi}{180}"),
  ]],
  ["Basic identities", [
   ("Pythagorean", r"\sin^2\theta + \cos^2\theta = 1"),
   ("Pythagorean, tan and sec", r"1 + \tan^2\theta = \sec^2\theta"),
   ("Ratios", r"\tan\theta = \frac{\sin\theta}{\cos\theta},\quad \sec\theta = \frac{1}{\cos\theta},\quad \csc\theta = \frac{1}{\sin\theta}"),
   ("Even and odd", r"\cos(-\theta) = \cos\theta,\quad \sin(-\theta) = -\sin\theta"),
   ("Quarter-turn shifts", r"\sin\theta = \cos(\theta - 90^\circ),\quad \cos\theta = \sin(\theta + 90^\circ)"),
   ("Half-turn shift", r"\cos(\theta \pm 180^\circ) = -\cos\theta"),
  ]],
  ["Sums, doubles and products", [
   ("Sine of a sum", r"\sin(a \pm b) = \sin a\cos b \pm \cos a\sin b"),
   ("Cosine of a sum", r"\cos(a \pm b) = \cos a\cos b \mp \sin a\sin b"),
   ("Double angle, sin", r"\sin 2\theta = 2\sin\theta\cos\theta"),
   ("Double angle, cos", r"\cos 2\theta = \cos^2\theta - \sin^2\theta = 2\cos^2\theta - 1"),
   ("Power reduction", r"\cos^2\theta = \frac{1 + \cos 2\theta}{2},\quad \sin^2\theta = \frac{1 - \cos 2\theta}{2}"),
   ("Product of cosines", r"\cos a\cos b = \tfrac12\left[\cos(a-b) + \cos(a+b)\right]"),
   ("Product of sines", r"\sin a\sin b = \tfrac12\left[\cos(a-b) - \cos(a+b)\right]"),
   ("Sine times cosine", r"\sin a\cos b = \tfrac12\left[\sin(a+b) + \sin(a-b)\right]"),
   ("Combining a cos and a sin", r"A\cos x + B\sin x = \sqrt{A^2+B^2}\,\cos(x - \varphi),\quad \tan\varphi = \frac{B}{A}"),
  ]],
  ["Euler and complex numbers", [
   ("Euler's formula", r"e^{j\theta} = \cos\theta + j\sin\theta"),
   ("Cosine from exponentials", r"\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2}"),
   ("Sine from exponentials", r"\sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j}"),
   ("Useful values", r"e^{j\pi/2} = j,\quad e^{j\pi} = -1,\quad e^{-j\pi/2} = -j"),
   ("Rectangular and polar", r"x + jy = |z|e^{j\theta},\quad |z| = \sqrt{x^2+y^2},\quad \theta = \operatorname{atan2}(y,x)"),
   ("Multiply and divide", r"z_1z_2 = |z_1||z_2|\,e^{j(\theta_1+\theta_2)},\quad \frac{z_1}{z_2} = \frac{|z_1|}{|z_2|}\,e^{j(\theta_1-\theta_2)}"),
   ("Conjugate and magnitude", r"z^* = x - jy,\quad zz^* = |z|^2"),
   ("De Moivre", r"(\cos\theta + j\sin\theta)^n = \cos n\theta + j\sin n\theta"),
  ]],
 ]],
 "g": ["Triangles and geometry", [
  ["Triangles", [
   ("Right triangle", r"\sin\theta = \frac{\text{opp}}{\text{hyp}},\quad \cos\theta = \frac{\text{adj}}{\text{hyp}},\quad \tan\theta = \frac{\text{opp}}{\text{adj}}"),
   ("Pythagoras", r"a^2 + b^2 = c^2"),
   ("Law of sines", r"\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}"),
   ("Law of cosines", r"c^2 = a^2 + b^2 - 2ab\cos C"),
   ("Area from two sides", r"\text{Area} = \tfrac12 ab\sin C"),
   ("Angle sum", r"A + B + C = 180^\circ"),
  ]],
  ["Circles and arcs", [
   ("Circumference and area", r"C = 2\pi r,\quad A = \pi r^2"),
   ("Arc length", r"s = r\theta\quad(\theta\ \text{in radians})"),
   ("Sector area", r"A = \tfrac12 r^2\theta"),
   ("Annulus (ring) area", r"A = \pi\left(b^2 - a^2\right)"),
   ("Ellipse area", r"A = \pi ab"),
  ]],
  ["Solids", [
   ("Sphere", r"A = 4\pi R^2,\quad V = \tfrac43\pi R^3"),
   ("Cylinder", r"A_{\text{side}} = 2\pi r h,\quad V = \pi r^2 h"),
   ("Cone", r"V = \tfrac13\pi r^2 h"),
   ("Spherical cap, half-angle θ₀", r"A = 2\pi R^2\left(1 - \cos\theta_0\right)"),
   ("Solid angle", r"\Omega = \frac{A}{R^2},\quad \text{whole sphere: } 4\pi\ \text{sr}"),
  ]],
 ]],
}

VEC = {
 "c": ["Coordinates and elements", [
  ["Converting points", [
   ("Cartesian from cylindrical", r"x = \rho\cos\phi,\quad y = \rho\sin\phi,\quad z = z"),
   ("Cylindrical from Cartesian", r"\rho = \sqrt{x^2+y^2},\quad \phi = \tan^{-1}\frac{y}{x},\quad z = z"),
   ("Cartesian from spherical", r"x = R\sin\theta\cos\phi,\quad y = R\sin\theta\sin\phi,\quad z = R\cos\theta"),
   ("Spherical from Cartesian", r"R = \sqrt{x^2+y^2+z^2},\quad \theta = \cos^{-1}\frac{z}{R},\quad \phi = \tan^{-1}\frac{y}{x}"),
   ("Cylindrical from spherical", r"\rho = R\sin\theta,\quad \phi = \phi,\quad z = R\cos\theta"),
   ("Spherical from cylindrical", r"R = \sqrt{r^2+z^2},\quad \theta = \cos^{-1}\frac{z}{R},\quad \phi = \phi"),
   ("Ranges", r"\rho \ge 0,\quad R \ge 0,\quad 0 \le \theta \le \pi,\quad 0 \le \phi < 2\pi"),
   ("Finding φ", r"\text{add }\pi\text{ to }\tan^{-1}\tfrac{y}{x}\text{ when }x<0,\quad\text{add }2\pi\text{ when }x>0,\ y<0"),
  ]],
  ["Converting unit vectors", [
   ("ρ̂", H(r"@r = @x\cos\phi + @y\sin\phi")),
   ("φ̂", H(r"@p = -@x\sin\phi + @y\cos\phi")),
   ("R̂", H(r"@R = @x\sin\theta\cos\phi + @y\sin\theta\sin\phi + @z\cos\theta")),
   ("θ̂", H(r"@t = @x\cos\theta\cos\phi + @y\cos\theta\sin\phi - @z\sin\theta")),
   ("x̂ and ŷ from ρ̂ and φ̂", H(r"@x = @r\cos\phi - @p\sin\phi,\quad @y = @r\sin\phi + @p\cos\phi")),
   ("x̂ from spherical", H(r"@x = @R\sin\theta\cos\phi + @t\cos\theta\cos\phi - @p\sin\phi")),
   ("ŷ from spherical", H(r"@y = @R\sin\theta\sin\phi + @t\cos\theta\sin\phi + @p\cos\phi")),
   ("ẑ from spherical", H(r"@z = @R\cos\theta - @t\sin\theta")),
   ("R̂ and θ̂ from ρ̂ and ẑ", H(r"@R = @r\sin\theta + @z\cos\theta,\quad @t = @r\cos\theta - @z\sin\theta")),
   ("ρ̂ from R̂ and θ̂", H(r"@r = @R\sin\theta + @t\cos\theta")),
   ("Right-handed order", H(r"@x\times@y = @z,\quad @r\times@p = @z,\quad @R\times@t = @p")),
  ]],
  ["Differential length", [
   ("Cartesian", H(r"d\mathbf{l} = @x\,dx + @y\,dy + @z\,dz")),
   ("Cylindrical", H(r"d\mathbf{l} = @r\,d\rho + @p\,\rho\,d\phi + @z\,dz")),
   ("Spherical", H(r"d\mathbf{l} = @R\,dR + @t\,R\,d\theta + @p\,R\sin\theta\,d\phi")),
  ]],
  ["Differential surface", [
   ("Cartesian", r"ds_x = dy\,dz,\quad ds_y = dx\,dz,\quad ds_z = dx\,dy"),
   ("Cylindrical", r"ds_\rho = \rho\,d\phi\,dz,\quad ds_\phi = d\rho\,dz,\quad ds_z = \rho\,d\rho\,d\phi"),
   ("Spherical, on a sphere", r"ds_R = R^2\sin\theta\,d\theta\,d\phi"),
   ("Spherical, other faces", r"ds_\theta = R\sin\theta\,dR\,d\phi,\quad ds_\phi = R\,dR\,d\theta"),
  ]],
  ["Differential volume", [
   ("Cartesian", r"dv = dx\,dy\,dz"),
   ("Cylindrical", r"dv = \rho\,d\rho\,d\phi\,dz"),
   ("Spherical", r"dv = R^2\sin\theta\,dR\,d\theta\,d\phi"),
  ]],
 ]],
 "ox": ["Cartesian operators", [
  ["Gradient of a scalar", [
   ("Gradient", H(r"\nabla V = @x\frac{\partial V}{\partial x} + @y\frac{\partial V}{\partial y} + @z\frac{\partial V}{\partial z}")),
   ("Directional derivative", H(r"\frac{dV}{dl} = \nabla V\cdot\hat{\mathbf{a}}_l")),
  ]],
  ["Divergence of a vector", [
   ("Divergence", r"\nabla\cdot\mathbf{A} = \frac{\partial A_x}{\partial x} + \frac{\partial A_y}{\partial y} + \frac{\partial A_z}{\partial z}"),
  ]],
  ["Curl of a vector", [
   ("Curl", H(r"\begin{aligned}\nabla\times\mathbf{A} &= @x\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right)\\ &\quad + @y\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right)\\ &\quad + @z\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right)\end{aligned}")),
  ]],
  ["Laplacian of a scalar", [
   ("Laplacian", r"\nabla^2 V = \frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} + \frac{\partial^2 V}{\partial z^2}"),
  ]],
  ["Laplacian of a vector", [
   ("Vector Laplacian", H(r"\nabla^2\mathbf{A} = @x\,\nabla^2 A_x + @y\,\nabla^2 A_y + @z\,\nabla^2 A_z")),
   ("Any system", H(r"\nabla^2\mathbf{A} = \nabla(\nabla\cdot\mathbf{A}) - \nabla\times(\nabla\times\mathbf{A})")),
  ]],
 ]],
 "oy": ["Cylindrical operators", [
  ["Gradient of a scalar", [
   ("Gradient", H(r"\nabla V = @r\frac{\partial V}{\partial \rho} + @p\frac{1}{\rho}\frac{\partial V}{\partial \phi} + @z\frac{\partial V}{\partial z}")),
   ("Directional derivative", H(r"\frac{dV}{dl} = \nabla V\cdot\hat{\mathbf{a}}_l")),
  ]],
  ["Divergence of a vector", [
   ("Divergence", r"\nabla\cdot\mathbf{A} = \frac{1}{\rho}\frac{\partial (\rho A_\rho)}{\partial \rho} + \frac{1}{\rho}\frac{\partial A_\phi}{\partial \phi} + \frac{\partial A_z}{\partial z}"),
  ]],
  ["Curl of a vector", [
   ("Curl", H(r"\begin{aligned}\nabla\times\mathbf{A} &= @r\left(\frac{1}{\rho}\frac{\partial A_z}{\partial \phi} - \frac{\partial A_\phi}{\partial z}\right)\\ &\quad + @p\left(\frac{\partial A_\rho}{\partial z} - \frac{\partial A_z}{\partial \rho}\right)\\ &\quad + @z\,\frac{1}{\rho}\left(\frac{\partial (\rho A_\phi)}{\partial \rho} - \frac{\partial A_\rho}{\partial \phi}\right)\end{aligned}")),
  ]],
  ["Laplacian of a scalar", [
   ("Laplacian", r"\nabla^2 V = \frac{1}{\rho}\frac{\partial}{\partial \rho}\left(\rho\frac{\partial V}{\partial \rho}\right) + \frac{1}{\rho^2}\frac{\partial^2 V}{\partial \phi^2} + \frac{\partial^2 V}{\partial z^2}"),
  ]],
  ["Laplacian of a vector", [
   ("ρ̂ part", r"(\nabla^2\mathbf{A})_\rho = \nabla^2 A_\rho - \frac{A_\rho}{\rho^2} - \frac{2}{\rho^2}\frac{\partial A_\phi}{\partial \phi}"),
   ("φ̂ part", r"(\nabla^2\mathbf{A})_\phi = \nabla^2 A_\phi - \frac{A_\phi}{\rho^2} + \frac{2}{\rho^2}\frac{\partial A_\rho}{\partial \phi}"),
   ("ẑ part", r"(\nabla^2\mathbf{A})_z = \nabla^2 A_z"),
   ("Components", r"\text{each }\nabla^2 A_i\text{ on the right is a scalar Laplacian}"),
   ("Any system", H(r"\nabla^2\mathbf{A} = \nabla(\nabla\cdot\mathbf{A}) - \nabla\times(\nabla\times\mathbf{A})")),
  ]],
 ]],
 "oz": ["Spherical operators", [
  ["Gradient of a scalar", [
   ("Gradient", H(r"\nabla V = @R\frac{\partial V}{\partial R} + @t\frac{1}{R}\frac{\partial V}{\partial \theta} + @p\frac{1}{R\sin\theta}\frac{\partial V}{\partial \phi}")),
   ("Directional derivative", H(r"\frac{dV}{dl} = \nabla V\cdot\hat{\mathbf{a}}_l")),
  ]],
  ["Divergence of a vector", [
   ("Divergence", r"\begin{aligned}\nabla\cdot\mathbf{A} &= \frac{1}{R^2}\frac{\partial (R^2A_R)}{\partial R} + \frac{1}{R\sin\theta}\frac{\partial (A_\theta\sin\theta)}{\partial \theta}\\ &\quad + \frac{1}{R\sin\theta}\frac{\partial A_\phi}{\partial \phi}\end{aligned}"),
  ]],
  ["Curl of a vector", [
   ("Curl", H(r"\begin{aligned}\nabla\times\mathbf{A} &= @R\,\frac{1}{R\sin\theta}\left(\frac{\partial (A_\phi\sin\theta)}{\partial \theta} - \frac{\partial A_\theta}{\partial \phi}\right)\\ &\quad + @t\,\frac{1}{R}\left(\frac{1}{\sin\theta}\frac{\partial A_R}{\partial \phi} - \frac{\partial (RA_\phi)}{\partial R}\right)\\ &\quad + @p\,\frac{1}{R}\left(\frac{\partial (RA_\theta)}{\partial R} - \frac{\partial A_R}{\partial \theta}\right)\end{aligned}")),
  ]],
  ["Laplacian of a scalar", [
   ("Laplacian", r"\begin{aligned}\nabla^2 V &= \frac{1}{R^2}\frac{\partial}{\partial R}\left(R^2\frac{\partial V}{\partial R}\right) \\ &\quad + \frac{1}{R^2\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial V}{\partial \theta}\right)\\ &\quad + \frac{1}{R^2\sin^2\theta}\frac{\partial^2 V}{\partial \phi^2}\end{aligned}"),
  ]],
  ["Laplacian of a vector", [
   ("R̂ part", r"\begin{aligned}(\nabla^2\mathbf{A})_R &= \nabla^2 A_R - \frac{2A_R}{R^2} - \frac{2}{R^2\sin\theta}\frac{\partial (A_\theta\sin\theta)}{\partial \theta}\\ &\quad - \frac{2}{R^2\sin\theta}\frac{\partial A_\phi}{\partial \phi}\end{aligned}"),
   ("θ̂ part", r"\begin{aligned}(\nabla^2\mathbf{A})_\theta &= \nabla^2 A_\theta - \frac{A_\theta}{R^2\sin^2\theta} + \frac{2}{R^2}\frac{\partial A_R}{\partial \theta}\\ &\quad - \frac{2\cos\theta}{R^2\sin^2\theta}\frac{\partial A_\phi}{\partial \phi}\end{aligned}"),
   ("φ̂ part", r"\begin{aligned}(\nabla^2\mathbf{A})_\phi &= \nabla^2 A_\phi - \frac{A_\phi}{R^2\sin^2\theta} + \frac{2}{R^2\sin\theta}\frac{\partial A_R}{\partial \phi}\\ &\quad + \frac{2\cos\theta}{R^2\sin^2\theta}\frac{\partial A_\theta}{\partial \phi}\end{aligned}"),
   ("Components", r"\text{each }\nabla^2 A_i\text{ on the right is a scalar Laplacian}"),
   ("Any system", H(r"\nabla^2\mathbf{A} = \nabla(\nabla\cdot\mathbf{A}) - \nabla\times(\nabla\times\mathbf{A})")),
  ]],
 ]],
 "a": ["Vector algebra and theorems", [
  ["Products", [
   ("Dot product", r"\mathbf{A}\cdot\mathbf{B} = AB\cos\theta_{AB} = A_xB_x + A_yB_y + A_zB_z"),
   ("Cross product", H(r"\mathbf{A}\times\mathbf{B} = \begin{vmatrix} @x & @y & @z \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix}")),
   ("Size of a cross product", r"|\mathbf{A}\times\mathbf{B}| = AB\sin\theta_{AB}"),
   ("Unit vector", H(r"\hat{\mathbf{a}} = \frac{\mathbf{A}}{|\mathbf{A}|}")),
   ("Right-hand cycles", H(r"@x\times@y = @z,\quad @r\times@p = @z,\quad @R\times@t = @p")),
   ("Scalar triple product", r"\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = \mathbf{B}\cdot(\mathbf{C}\times\mathbf{A}) = \mathbf{C}\cdot(\mathbf{A}\times\mathbf{B})"),
   ("Vector triple product", r"\mathbf{A}\times(\mathbf{B}\times\mathbf{C}) = \mathbf{B}(\mathbf{A}\cdot\mathbf{C}) - \mathbf{C}(\mathbf{A}\cdot\mathbf{B})"),
  ]],
  ["Identities", [
   ("Curl of a gradient", r"\nabla\times(\nabla V) = 0"),
   ("Divergence of a curl", r"\nabla\cdot(\nabla\times\mathbf{A}) = 0"),
   ("Curl of a curl", r"\nabla\times(\nabla\times\mathbf{A}) = \nabla(\nabla\cdot\mathbf{A}) - \nabla^2\mathbf{A}"),
   ("Laplacian", r"\nabla^2 V = \nabla\cdot(\nabla V)"),
   ("Product rule, divergence", r"\nabla\cdot(V\mathbf{A}) = V\,\nabla\cdot\mathbf{A} + \mathbf{A}\cdot\nabla V"),
  ]],
  ["Theorems", [
   ("Divergence theorem", r"\int_v \nabla\cdot\mathbf{A}\,dv = \oint_S \mathbf{A}\cdot d\mathbf{s}"),
   ("Stokes's theorem", r"\int_S (\nabla\times\mathbf{A})\cdot d\mathbf{s} = \oint_C \mathbf{A}\cdot d\mathbf{l}"),
   ("Gradient theorem", r"\int_a^b \nabla V\cdot d\mathbf{l} = V(b) - V(a)"),
  ]],
 ]],
}

PHASOR = {
 "p": ["Phasors", [
  ["Time domain and phasor domain", [
   ("Definition", r"v(t) = \mathfrak{Re}\left[\tilde V e^{j\omega t}\right]"),
   ("Cosine", r"A\cos(\omega t + \phi)\ \leftrightarrow\ A e^{j\phi}"),
   ("Sine", r"A\sin(\omega t + \phi)\ \leftrightarrow\ A e^{j(\phi - \pi/2)} = -jAe^{j\phi}"),
   ("Derivative", r"\frac{dv}{dt}\ \leftrightarrow\ j\omega\tilde V"),
   ("Integral", r"\int v\,dt\ \leftrightarrow\ \frac{\tilde V}{j\omega}"),
   ("Travelling wave", r"A\cos(\omega t - \beta z + \phi)\ \leftrightarrow\ A e^{j\phi}e^{-j\beta z}"),
  ]],
  ["Circuits", [
   ("Impedances", r"Z_R = R,\quad Z_L = j\omega L,\quad Z_C = \frac{1}{j\omega C}"),
   ("Ohm's law", r"\tilde V = Z\tilde I"),
   ("RMS of a sinusoid", r"V_{\text{rms}} = \frac{|\tilde V|}{\sqrt2}"),
   ("Average power", r"P_{\text{av}} = \tfrac12\,\mathfrak{Re}\left[\tilde V\tilde I^*\right]"),
  ]],
  ["Waves", [
   ("Angular frequency and period", r"\omega = 2\pi f,\quad T = \frac1f"),
   ("Wavenumber", r"\beta = \frac{2\pi}{\lambda}"),
   ("Phase velocity", r"u_p = \frac{\omega}{\beta} = f\lambda"),
   ("Direction of travel", r"\cos(\omega t - \beta z)\ \text{moves toward } +z,\quad \cos(\omega t + \beta z)\ \text{toward } -z"),
   ("Attenuation in dB", r"A = 20\log_{10} e^{\alpha z} = 8.686\,\alpha z\ \text{dB}"),
  ]],
 ]],
}

ES = {
 "f": ["Fields and potentials", [
  ["Laws", [
   ("Coulomb's law", H(r"\mathbf{F}_{12} = \frac{q_1q_2}{4\pi\varepsilon R_{12}^2}\,@R_{12}")),
   ("Gauss's law", r"\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_{\text{enc}},\quad \nabla\cdot\mathbf{D} = \rho_v"),
   ("Field and potential", r"\mathbf{E} = -\nabla V,\quad V_{ab} = -\int_b^a \mathbf{E}\cdot d\mathbf{l}"),
   ("Poisson and Laplace", r"\nabla^2 V = -\frac{\rho_v}{\varepsilon},\quad \nabla^2 V = 0\ \text{where}\ \rho_v = 0"),
   ("D and E", r"\mathbf{D} = \varepsilon\mathbf{E} = \varepsilon_r\varepsilon_0\mathbf{E}"),
  ]],
  ["Standard fields", [
   ("Point charge", H(r"\mathbf{E} = \frac{Q}{4\pi\varepsilon R^2}\,@R,\quad V = \frac{Q}{4\pi\varepsilon R}")),
   ("Infinite line charge", H(r"\mathbf{E} = \frac{\rho_\ell}{2\pi\varepsilon \rho}\,@r")),
   ("Infinite sheet of charge", H(r"\mathbf{E} = \frac{\rho_s}{2\varepsilon}\,@n")),
   ("Ring on its axis, radius a", H(r"\mathbf{E} = @z\,\frac{Qz}{4\pi\varepsilon\left(a^2+z^2\right)^{3/2}}")),
   ("Disk on its axis, radius a (z > 0)", H(r"\mathbf{E} = @z\,\frac{\rho_s}{2\varepsilon}\left[1 - \frac{z}{\sqrt{a^2+z^2}}\right]")),
   ("Uniform sphere, inside (R ≤ a)", H(r"\mathbf{E} = @R\,\frac{\rho_v R}{3\varepsilon}")),
   ("Uniform sphere, outside (R ≥ a)", H(r"\mathbf{E} = @R\,\frac{\rho_v a^3}{3\varepsilon R^2}")),
   ("Electric dipole, far away", H(r"V = \frac{p\cos\theta}{4\pi\varepsilon R^2},\quad p = qd")),
  ]],
 ]],
 "c": ["Capacitance, energy, boundaries", [
  ["Capacitance", [
   ("Definition", r"C = \frac{Q}{V}"),
   ("Parallel plates", r"C = \frac{\varepsilon A}{d}"),
   ("Coax, per metre", r"C' = \frac{2\pi\varepsilon}{\ln(b/a)}"),
   ("Concentric spheres", r"C = \frac{4\pi\varepsilon ab}{b - a}"),
   ("Isolated sphere", r"C = 4\pi\varepsilon a"),
   ("Two-wire line, per metre", r"C' = \frac{\pi\varepsilon}{\ln\!\left[(D/d) + \sqrt{(D/d)^2 - 1}\right]}"),
  ]],
  ["Energy", [
   ("Capacitor", r"W_e = \tfrac12 CV^2 = \frac{Q^2}{2C}"),
   ("Energy density", r"w_e = \tfrac12\varepsilon E^2"),
   ("From the field", r"W_e = \tfrac12\int_v \varepsilon E^2\,dv"),
  ]],
  ["Boundary conditions", [
   ("Tangential E", r"E_{1t} = E_{2t}"),
   ("Normal D", r"D_{1n} - D_{2n} = \rho_s"),
   ("No surface charge", r"\varepsilon_1E_{1n} = \varepsilon_2E_{2n}"),
   ("At a conductor", H(r"E_t = 0,\quad D_n = \rho_s,\quad \mathbf{E}\ \text{inside} = 0")),
   ("Field-line refraction", r"\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}"),
  ]],
 ]],
 "m": ["Constants and materials", [
  ["Physical constants", [
   ("Permittivity of free space", r"\varepsilon_0 = 8.854\times10^{-12}\ \text{F/m} \approx \frac{10^{-9}}{36\pi}\ \text{F/m}"),
   ("Permeability of free space", r"\mu_0 = 4\pi\times10^{-7}\ \text{H/m}"),
   ("Speed of light", r"c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 2.998\times10^{8}\ \text{m/s}"),
   ("Impedance of free space", r"\eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = 376.7\ \Omega \approx 120\pi\ \Omega"),
   ("Electron charge", r"e = 1.602\times10^{-19}\ \text{C}"),
   ("Electron mass", r"m_e = 9.109\times10^{-31}\ \text{kg}"),
  ]],
  ["Relative permittivity εᵣ (typical)", [
   ("Vacuum and air", r"\varepsilon_r = 1\ \ (\text{air: } 1.0006)"),
   ("Teflon", r"\varepsilon_r \approx 2.1"),
   ("Polyethylene", r"\varepsilon_r \approx 2.25"),
   ("Polystyrene", r"\varepsilon_r \approx 2.6"),
   ("Quartz", r"\varepsilon_r \approx 3.8\text{–}5"),
   ("Glass", r"\varepsilon_r \approx 4.5\text{–}10"),
   ("Mica", r"\varepsilon_r \approx 5.4\text{–}6"),
   ("Silicon", r"\varepsilon_r \approx 11.7"),
   ("Water (distilled)", r"\varepsilon_r \approx 81"),
  ]],
 ]],
}

COND = {
 "c": ["Current and conductors", [
  ["Relations", [
   ("Current density", r"\mathbf{J} = \rho_v\mathbf{u} = \sigma\mathbf{E}"),
   ("Current through a surface", r"I = \int_S \mathbf{J}\cdot d\mathbf{s}"),
   ("Drift velocity", r"\mathbf{u}_e = -\mu_e\mathbf{E},\quad \sigma = N_e\,e\,\mu_e"),
   ("Resistance of a uniform wire", r"R = \frac{\ell}{\sigma A}"),
   ("Resistance in general", r"R = \frac{V}{I} = \frac{-\int \mathbf{E}\cdot d\mathbf{l}}{\int_S \sigma\mathbf{E}\cdot d\mathbf{s}}"),
   ("Coax leakage, per metre", r"G' = \frac{2\pi\sigma}{\ln(b/a)}"),
   ("Conductance and capacitance", r"\frac{G}{C} = \frac{\sigma}{\varepsilon}"),
   ("Joule's law", r"P = \int_v \mathbf{E}\cdot\mathbf{J}\,dv = I^2R"),
   ("Continuity", r"\nabla\cdot\mathbf{J} = -\frac{\partial\rho_v}{\partial t}"),
   ("Charge relaxation time", r"\tau_r = \frac{\varepsilon}{\sigma}"),
  ]],
  ["Conductivity σ in S/m (typical)", [
   ("Silver", r"\sigma \approx 6.2\times10^{7}"),
   ("Copper", r"\sigma \approx 5.8\times10^{7}"),
   ("Gold", r"\sigma \approx 4.1\times10^{7}"),
   ("Aluminium", r"\sigma \approx 3.5\times10^{7}"),
   ("Iron", r"\sigma \approx 10^{7}"),
   ("Sea water", r"\sigma \approx 4"),
   ("Fresh water", r"\sigma \approx 10^{-3}"),
   ("Dry soil", r"\sigma \approx 10^{-4}"),
   ("Glass", r"\sigma \approx 10^{-12}"),
   ("Rubber", r"\sigma \approx 10^{-15}"),
  ]],
 ]],
}

MS = {
 "f": ["Forces and fields", [
  ["Laws", [
   ("Lorentz force", r"\mathbf{F} = q\left(\mathbf{E} + \mathbf{u}\times\mathbf{B}\right)"),
   ("Force on a wire", r"\mathbf{F} = I\int_C d\mathbf{l}\times\mathbf{B}"),
   ("Biot–Savart law", H(r"d\mathbf{H} = \frac{I}{4\pi}\,\frac{d\mathbf{l}\times@R}{R^2}")),
   ("Ampère's law", r"\oint_C \mathbf{H}\cdot d\mathbf{l} = I_{\text{enc}},\quad \nabla\times\mathbf{H} = \mathbf{J}"),
   ("No magnetic charge", r"\oint_S \mathbf{B}\cdot d\mathbf{s} = 0,\quad \nabla\cdot\mathbf{B} = 0"),
   ("B and H", r"\mathbf{B} = \mu\mathbf{H} = \mu_r\mu_0\mathbf{H}"),
   ("Vector potential", r"\mathbf{B} = \nabla\times\mathbf{A}"),
  ]],
  ["Standard fields", [
   ("Infinite straight wire", H(r"\mathbf{H} = @p\,\frac{I}{2\pi \rho}")),
   ("Finite wire segment", H(r"\mathbf{H} = @p\,\frac{I}{4\pi \rho}\left(\cos\theta_1 - \cos\theta_2\right)")),
   ("Segment of length ℓ, at its midpoint plane", H(r"\mathbf{H} = @p\,\frac{I\ell}{2\pi \rho\sqrt{4\rho^2 + \ell^2}}")),
   ("Loop on its axis, radius a", H(r"\mathbf{H} = @z\,\frac{Ia^2}{2\left(a^2+z^2\right)^{3/2}}")),
   ("Loop at its centre", H(r"\mathbf{H} = @z\,\frac{I}{2a}")),
   ("Long solenoid, inside", H(r"\mathbf{H} \approx @z\,nI = @z\,\frac{NI}{\ell}")),
   ("Toroid, inside", H(r"\mathbf{H} = @p\,\frac{NI}{2\pi \rho}")),
   ("Coax, inside the inner conductor", H(r"\mathbf{H} = @p\,\frac{I\rho}{2\pi a^2}\quad (\rho \le a)")),
   ("Coax, between conductors", H(r"\mathbf{H} = @p\,\frac{I}{2\pi \rho}\quad (a \le \rho \le b)")),
   ("Infinite current sheet", H(r"\mathbf{H} = \tfrac12\,\mathbf{J}_s\times@n")),
  ]],
 ]],
 "i": ["Inductance, energy, materials", [
  ["Forces and torque", [
   ("Parallel wires, per metre", r"F' = \frac{\mu_0I_1I_2}{2\pi d}\quad (\text{same direction: attract})"),
   ("Magnetic moment of a loop", H(r"\mathbf{m} = @n\,NIA")),
   ("Torque on a loop", r"\mathbf{T} = \mathbf{m}\times\mathbf{B}"),
  ]],
  ["Inductance and energy", [
   ("Definition", r"L = \frac{\Lambda}{I} = \frac{N\Phi}{I}"),
   ("Solenoid", r"L = \frac{\mu N^2 A}{\ell}"),
   ("Coax, per metre", r"L' = \frac{\mu}{2\pi}\ln\frac{b}{a}"),
   ("Two-wire line, per metre", r"L' = \frac{\mu}{\pi}\ln\!\left[(D/d) + \sqrt{(D/d)^2 - 1}\right]"),
   ("Toroid, thin", r"L = \frac{\mu N^2 A}{2\pi \rho}"),
   ("Energy in an inductor", r"W_m = \tfrac12 LI^2"),
   ("Energy density", r"w_m = \tfrac12\mu H^2"),
  ]],
  ["Boundary conditions", [
   ("Normal B", r"B_{1n} = B_{2n}"),
   ("Tangential H", H(r"@n_2\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) = \mathbf{J}_s")),
   ("No surface current", r"H_{1t} = H_{2t}"),
  ]],
  ["Relative permeability μᵣ (typical)", [
   ("Most materials (air, copper, water)", r"\mu_r \approx 1"),
   ("Cobalt", r"\mu_r \approx 250"),
   ("Nickel", r"\mu_r \approx 600"),
   ("Iron (pure)", r"\mu_r \approx 4000"),
   ("Silicon iron", r"\mu_r \approx 7000"),
   ("Mumetal", r"\mu_r \approx 10^{5}"),
  ]],
 ]],
}

TV = {
 "m": ["Maxwell's equations", [
  ["Differential form", [
   ("Gauss's law", r"\nabla\cdot\mathbf{D} = \rho_v"),
   ("Faraday's law", r"\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}"),
   ("No magnetic charge", r"\nabla\cdot\mathbf{B} = 0"),
   ("Ampère's law with displacement current", r"\nabla\times\mathbf{H} = \mathbf{J} + \frac{\partial\mathbf{D}}{\partial t}"),
  ]],
  ["Integral form", [
   ("Gauss's law", r"\oint_S \mathbf{D}\cdot d\mathbf{s} = Q"),
   ("Faraday's law", r"\oint_C \mathbf{E}\cdot d\mathbf{l} = -\frac{d}{dt}\int_S \mathbf{B}\cdot d\mathbf{s}"),
   ("No magnetic charge", r"\oint_S \mathbf{B}\cdot d\mathbf{s} = 0"),
   ("Ampère's law", r"\oint_C \mathbf{H}\cdot d\mathbf{l} = I + \int_S \frac{\partial\mathbf{D}}{\partial t}\cdot d\mathbf{s}"),
  ]],
  ["Phasor form (sinusoidal fields)", [
   ("Faraday", r"\nabla\times\tilde{\mathbf{E}} = -j\omega\mu\tilde{\mathbf{H}}"),
   ("Ampère", r"\nabla\times\tilde{\mathbf{H}} = (\sigma + j\omega\varepsilon)\tilde{\mathbf{E}}"),
  ]],
 ]],
 "i": ["Induction and boundaries", [
  ["Induction", [
   ("Faraday, N turns", r"V_{\text{emf}} = -N\frac{d\Phi}{dt},\quad \Phi = \int_S \mathbf{B}\cdot d\mathbf{s}"),
   ("Transformer emf", r"V_{\text{emf}}^{\text{tr}} = -N\int_S \frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{s}"),
   ("Motional emf", r"V_{\text{emf}}^{\text{m}} = \oint_C (\mathbf{u}\times\mathbf{B})\cdot d\mathbf{l}"),
   ("Sliding bar, B normal to the circuit", r"|V_{\text{emf}}| = uB\ell"),
   ("Rotating coil (normal along B at t = 0)", r"V_{\text{emf}} = NAB\omega\sin\omega t"),
   ("Ideal transformer", r"\frac{V_1}{V_2} = \frac{N_1}{N_2},\quad \frac{I_1}{I_2} = \frac{N_2}{N_1},\quad R_{\text{in}} = \left(\frac{N_1}{N_2}\right)^2R_L"),
  ]],
  ["Currents and charge", [
   ("Displacement current density", r"\mathbf{J}_d = \frac{\partial\mathbf{D}}{\partial t}"),
   ("Displacement current in a capacitor", r"I_d = C\frac{dV}{dt}"),
   ("Conduction vs displacement", r"\frac{|\mathbf{J}|}{|\mathbf{J}_d|} = \frac{\sigma}{\omega\varepsilon}"),
   ("Continuity", r"\nabla\cdot\mathbf{J} = -\frac{\partial\rho_v}{\partial t}"),
   ("Charge relaxation", r"\rho_v(t) = \rho_{v0}\,e^{-t/\tau_r},\quad \tau_r = \frac{\varepsilon}{\sigma}"),
  ]],
  ["General boundary conditions", [
   ("Tangential E", H(r"@n_2\times\left(\mathbf{E}_1 - \mathbf{E}_2\right) = 0")),
   ("Normal D", H(r"@n_2\cdot\left(\mathbf{D}_1 - \mathbf{D}_2\right) = \rho_s")),
   ("Normal B", H(r"@n_2\cdot\left(\mathbf{B}_1 - \mathbf{B}_2\right) = 0")),
   ("Tangential H", H(r"@n_2\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) = \mathbf{J}_s")),
   ("Unit normal", H(r"@n_2\ \text{points from medium 2 into medium 1}")),
  ]],
 ]],
}

PW = {
 "w": ["Plane waves", [
  ["Lossless media", [
   ("Wavenumber", r"k = \omega\sqrt{\mu\varepsilon} = \frac{2\pi}{\lambda}"),
   ("Phase velocity", r"u_p = \frac{1}{\sqrt{\mu\varepsilon}} = \frac{c}{\sqrt{\mu_r\varepsilon_r}}"),
   ("Wavelength", r"\lambda = \frac{u_p}{f} = \frac{\lambda_0}{\sqrt{\mu_r\varepsilon_r}}"),
   ("Intrinsic impedance", r"\eta = \sqrt{\frac{\mu}{\varepsilon}} = \eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}}"),
   ("Wave toward +z", H(r"\tilde{\mathbf{E}} = @x E_0e^{-jkz},\quad \tilde{\mathbf{H}} = @y\frac{E_0}{\eta}e^{-jkz}")),
   ("H from E", H(r"\tilde{\mathbf{H}} = \frac{1}{\eta}\,@k\times\tilde{\mathbf{E}}").replace("@k", r"\hat{\mathbf{k}}")),
   ("Average power density", H(r"\mathbf{S}_{\text{av}} = @z\,\frac{|E_0|^2}{2\eta}")),
  ]],
  ["Lossy media", [
   ("Complex permittivity", r"\varepsilon_c = \varepsilon' - j\varepsilon'',\quad \varepsilon'' = \frac{\sigma}{\omega}"),
   ("Propagation constant", r"\gamma = \alpha + j\beta = j\omega\sqrt{\mu\varepsilon_c}"),
   ("Attenuation constant", r"\alpha = \omega\left\{\frac{\mu\varepsilon'}{2}\left[\sqrt{1 + \left(\frac{\varepsilon''}{\varepsilon'}\right)^2} - 1\right]\right\}^{1/2}"),
   ("Phase constant", r"\beta = \omega\left\{\frac{\mu\varepsilon'}{2}\left[\sqrt{1 + \left(\frac{\varepsilon''}{\varepsilon'}\right)^2} + 1\right]\right\}^{1/2}"),
   ("Impedance", r"\eta_c = \sqrt{\frac{\mu}{\varepsilon_c}} = |\eta_c|e^{j\theta_\eta}"),
   ("Field decay", H(r"\tilde{\mathbf{E}} = @x E_0e^{-\alpha z}e^{-j\beta z}")),
   ("Average power density", H(r"\mathbf{S}_{\text{av}} = @z\,\frac{|E_0|^2}{2|\eta_c|}\,e^{-2\alpha z}\cos\theta_\eta")),
  ]],
  ["Approximations", [
   ("Low-loss dielectric (ε″/ε′ < 0.01)", r"\alpha \approx \frac{\sigma}{2}\sqrt{\frac{\mu}{\varepsilon}},\quad \beta \approx \omega\sqrt{\mu\varepsilon},\quad \eta_c \approx \sqrt{\frac{\mu}{\varepsilon}}"),
   ("Good conductor (ε″/ε′ > 100)", r"\alpha = \beta \approx \sqrt{\pi f\mu\sigma},\quad \eta_c \approx (1+j)\frac{\alpha}{\sigma}"),
   ("Skin depth", r"\delta_s = \frac{1}{\alpha} \approx \frac{1}{\sqrt{\pi f\mu\sigma}}"),
   ("Skin depth of copper", r"\delta_s \approx \frac{66}{\sqrt{f\,[\text{MHz}]}}\ \mu\text{m}"),
   ("Surface resistance", r"R_s = \frac{1}{\sigma\delta_s} = \sqrt{\frac{\pi f\mu}{\sigma}}"),
  ]],
 ]],
}

POL = {
 "p": ["Polarization", [
  ["Describing the wave (toward +z)", [
   ("Field", H(r"\tilde{\mathbf{E}} = \left(@x a_x + @y a_ye^{j\delta}\right)e^{-jkz}")),
   ("Auxiliary angle", r"\tan\psi_0 = \frac{a_y}{a_x},\quad 0 \le \psi_0 \le 90^\circ"),
   ("Rotation angle", r"\tan 2\gamma = \tan 2\psi_0\cos\delta"),
   ("Ellipticity angle", r"\sin 2\chi = \sin 2\psi_0\sin\delta,\quad -45^\circ \le \chi \le 45^\circ"),
   ("Axial ratio", r"R = \frac{1}{|\tan\chi|}"),
  ]],
  ["Which kind", [
   ("Linear", r"\delta = 0\ \text{or}\ \pm180^\circ"),
   ("Circular", r"a_x = a_y\ \text{and}\ \delta = \pm90^\circ"),
   ("Left-handed", r"0 < \delta < 180^\circ\quad(\chi > 0)"),
   ("Right-handed", r"-180^\circ < \delta < 0\quad(\chi < 0)"),
   ("LHC wave", H(r"\tilde{\mathbf{E}} = a\left(@x + j@y\right)e^{-jkz}")),
   ("RHC wave", H(r"\tilde{\mathbf{E}} = a\left(@x - j@y\right)e^{-jkz}")),
  ]],
 ]],
}

BND = {
 "n": ["Normal incidence", [
  ["Two media", [
   ("Reflection coefficient", r"\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}"),
   ("Transmission coefficient", r"\tau = \frac{2\eta_2}{\eta_2 + \eta_1} = 1 + \Gamma"),
   ("Non-magnetic media", r"\Gamma = \frac{n_1 - n_2}{n_1 + n_2}"),
   ("Index of refraction", r"n = \sqrt{\mu_r\varepsilon_r}"),
   ("Reflected power fraction", r"R = |\Gamma|^2"),
   ("Transmitted power fraction (lossless)", r"T = |\tau|^2\frac{\eta_1}{\eta_2} = 1 - |\Gamma|^2"),
   ("Standing-wave ratio", r"S = \frac{1 + |\Gamma|}{1 - |\Gamma|}"),
   ("Perfect conductor", r"\Gamma = -1,\quad \tilde E_1 = -2jE_0\sin k_1z"),
  ]],
  ["Coatings", [
   ("Quarter-wave antireflection layer", r"n_2 = \sqrt{n_1n_3},\quad d = \frac{\lambda_0}{4n_2}"),
  ]],
 ]],
 "o": ["Oblique incidence", [
  ["Angles", [
   ("Reflection", r"\theta_r = \theta_i"),
   ("Snell's law", r"n_1\sin\theta_i = n_2\sin\theta_t"),
   ("Critical angle (n₁ > n₂)", r"\theta_c = \sin^{-1}\frac{n_2}{n_1}"),
   ("Brewster angle, parallel (μ₁ = μ₂)", r"\theta_B = \tan^{-1}\sqrt{\frac{\varepsilon_2}{\varepsilon_1}} = \tan^{-1}\frac{n_2}{n_1}"),
   ("Fibre acceptance angle", r"\sin\theta_a = \frac{1}{n_0}\sqrt{n_f^2 - n_c^2}"),
  ]],
  ["Fresnel coefficients", [
   ("Perpendicular (TE), Γ", r"\Gamma_\perp = \frac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t}"),
   ("Perpendicular (TE), τ", r"\tau_\perp = \frac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_i + \eta_1\cos\theta_t} = 1 + \Gamma_\perp"),
   ("Parallel (TM), Γ", r"\Gamma_\parallel = \frac{\eta_2\cos\theta_t - \eta_1\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}"),
   ("Parallel (TM), τ", r"\tau_\parallel = \frac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}"),
   ("Power fractions", r"R = |\Gamma|^2,\quad T = 1 - R\ \ (\text{lossless})"),
  ]],
 ]],
}

TL = {
 "l": ["Line basics", [
  ["Line parameters", [
   ("Propagation constant", r"\gamma = \alpha + j\beta = \sqrt{(R' + j\omega L')(G' + j\omega C')}"),
   ("Characteristic impedance", r"Z_0 = \sqrt{\frac{R' + j\omega L'}{G' + j\omega C'}}"),
   ("Lossless line", r"\beta = \omega\sqrt{L'C'},\quad Z_0 = \sqrt{\frac{L'}{C'}},\quad u_p = \frac{1}{\sqrt{L'C'}} = \frac{c}{\sqrt{\varepsilon_r}}"),
   ("Wavelength on the line", r"\lambda = \frac{u_p}{f} = \frac{\lambda_0}{\sqrt{\varepsilon_r}}"),
  ]],
  ["Coax (radii a < b)", [
   ("R′", r"R' = \frac{R_s}{2\pi}\left(\frac1a + \frac1b\right),\quad R_s = \sqrt{\frac{\pi f\mu_c}{\sigma_c}}"),
   ("L′ and C′", r"L' = \frac{\mu}{2\pi}\ln\frac{b}{a},\quad C' = \frac{2\pi\varepsilon}{\ln(b/a)}"),
   ("G′", r"G' = \frac{2\pi\sigma}{\ln(b/a)}"),
   ("Z₀ (lossless)", r"Z_0 = \frac{60}{\sqrt{\varepsilon_r}}\ln\frac{b}{a}\ \Omega"),
  ]],
  ["Two-wire line (diameter d, spacing D)", [
   ("R′", r"R' = \frac{2R_s}{\pi d}"),
   ("L′ and C′", r"L' = \frac{\mu}{\pi}\ln\!\left[\tfrac{D}{d} + \sqrt{\left(\tfrac{D}{d}\right)^2 - 1}\right],\quad C' = \frac{\pi\varepsilon}{\ln\!\left[\tfrac{D}{d} + \sqrt{\left(\tfrac{D}{d}\right)^2 - 1}\right]}"),
   ("Z₀ (lossless)", r"Z_0 = \frac{120}{\sqrt{\varepsilon_r}}\ln\!\left[\tfrac{D}{d} + \sqrt{\left(\tfrac{D}{d}\right)^2 - 1}\right]\ \Omega"),
  ]],
  ["Parallel plates (width w, gap d)", [
   ("R′ and G′", r"R' = \frac{2R_s}{w},\quad G' = \frac{\sigma w}{d}"),
   ("L′ and C′", r"L' = \frac{\mu d}{w},\quad C' = \frac{\varepsilon w}{d}"),
   ("Z₀ (lossless)", r"Z_0 = \frac{120\pi}{\sqrt{\varepsilon_r}}\,\frac{d}{w}\ \Omega"),
  ]],
 ]],
 "z": ["Impedance and reflection", [
  ["Reflection", [
   ("Load reflection coefficient", r"\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0} = \frac{z_L - 1}{z_L + 1}"),
   ("Voltage on the line", r"\tilde V(d) = V_0^+\left(e^{j\beta d} + \Gamma e^{-j\beta d}\right)"),
   ("Γ seen at distance d", r"\Gamma_d = \Gamma e^{-j2\beta d}"),
   ("VSWR", r"S = \frac{|\tilde V|_{\max}}{|\tilde V|_{\min}} = \frac{1 + |\Gamma|}{1 - |\Gamma|},\quad |\Gamma| = \frac{S - 1}{S + 1}"),
   ("Voltage maxima", r"d_{\max} = \frac{\theta_r\lambda}{4\pi} + \frac{n\lambda}{2},\quad |\tilde V|_{\max} = |V_0^+|(1 + |\Gamma|)"),
   ("Voltage minima", r"d_{\min} = d_{\max} \pm \frac{\lambda}{4},\quad |\tilde V|_{\min} = |V_0^+|(1 - |\Gamma|)"),
   ("Power to the load", r"P_{\text{av}} = \frac{|V_0^+|^2}{2Z_0}\left(1 - |\Gamma|^2\right)"),
  ]],
  ["Input impedance (lossless)", [
   ("General", r"Z_{\text{in}} = Z_0\,\frac{Z_L + jZ_0\tan\beta\ell}{Z_0 + jZ_L\tan\beta\ell}"),
   ("Shorted line", r"Z_{\text{in}}^{\text{sc}} = jZ_0\tan\beta\ell"),
   ("Open line", r"Z_{\text{in}}^{\text{oc}} = -jZ_0\cot\beta\ell"),
   ("From open and short", r"Z_0 = \sqrt{Z_{\text{in}}^{\text{sc}}Z_{\text{in}}^{\text{oc}}}"),
   ("Half-wave line", r"\ell = \frac{n\lambda}{2}:\quad Z_{\text{in}} = Z_L"),
   ("Quarter-wave line", r"\ell = \frac{\lambda}{4} + \frac{n\lambda}{2}:\quad Z_{\text{in}} = \frac{Z_0^2}{Z_L}"),
   ("Matched line", r"Z_L = Z_0:\quad Z_{\text{in}} = Z_0,\ \Gamma = 0"),
   ("Electrical length", r"\beta\ell = \frac{2\pi\ell}{\lambda}\ \text{rad} = 360^\circ\,\frac{\ell}{\lambda}"),
  ]],
 ]],
 "m": ["Smith chart, matching, transients", [
  ["Smith chart", [
   ("Normalized impedance", r"z = \frac{Z}{Z_0} = r + jx,\quad y = \frac1z = g + jb"),
   ("z and Γ", r"\Gamma = \frac{z - 1}{z + 1},\quad z = \frac{1 + \Gamma}{1 - \Gamma}"),
   ("Moving toward the generator", r"\text{rotate clockwise by } 2\beta d"),
   ("One full turn", r"\text{half a wavelength } (\lambda/2)"),
   ("Impedance to admittance", r"y\ \text{is } z\ \text{rotated by } 180^\circ\ (\lambda/4)"),
  ]],
  ["Matching", [
   ("Quarter-wave transformer (real load)", r"Z_1 = \sqrt{Z_0R_L}"),
   ("Shunt stub", r"y_{\text{in}}(d) = 1 + jb,\quad y_{\text{stub}} = -jb"),
   ("Shorted stub", r"y_{\text{stub}} = -j\cot\beta\ell = -jb\ \Rightarrow\ \ell = \frac{\lambda}{2\pi}\cot^{-1}b"),
   ("Open stub (add λ/2 if ℓ comes out negative)", r"y_{\text{stub}} = j\tan\beta\ell = -jb\ \Rightarrow\ \ell = \frac{\lambda}{2\pi}\tan^{-1}(-b)"),
   ("Series element", r"z_{\text{in}}(d) = 1 + jx,\quad \text{add } -jx\ \text{in series}"),
   ("Lumped element at f", r"jX > 0:\ L = \frac{X}{\omega},\qquad jX < 0:\ C = \frac{1}{\omega|X|}"),
  ]],
  ["Transients (step source)", [
   ("First wave launched", r"V_1^+ = \frac{V_gZ_0}{R_g + Z_0}"),
   ("Reflection at the ends", r"\Gamma_L = \frac{R_L - Z_0}{R_L + Z_0},\quad \Gamma_g = \frac{R_g - Z_0}{R_g + Z_0}"),
   ("One-way delay", r"T = \frac{\ell}{u_p}"),
   ("Steady state", r"V_\infty = \frac{V_gR_L}{R_g + R_L},\quad I_\infty = \frac{V_g}{R_g + R_L}"),
   ("Current waves", r"I^+ = \frac{V^+}{Z_0},\quad I^- = -\frac{V^-}{Z_0}"),
  ]],
 ]],
}

# Logarithms and exponentials, listed after the trig sets.
TRIG["l"] = ["Logarithms and exponentials", [
  ["Definitions", [
   ("Logarithm", r"y = \log_b x \iff b^y = x,\quad x > 0,\ b > 0,\ b \ne 1"),
   ("Natural log", r"\ln x = \log_e x,\quad e \approx 2.71828"),
   ("Inverses", r"b^{\log_b x} = x,\quad \log_b b^x = x,\quad e^{\ln x} = x"),
   ("Special values", r"\log_b 1 = 0,\quad \log_b b = 1,\quad \ln e = 1,\quad \ln 1 = 0"),
  ]],
  ["Log rules", [
   ("Product", r"\log_b (xy) = \log_b x + \log_b y"),
   ("Quotient", r"\log_b \frac{x}{y} = \log_b x - \log_b y"),
   ("Power", r"\log_b x^n = n\log_b x"),
   ("Reciprocal", r"\log_b \frac{1}{x} = -\log_b x"),
   ("Root", r"\log_b \sqrt[n]{x} = \frac{1}{n}\log_b x"),
   ("Change of base", r"\log_b x = \frac{\ln x}{\ln b} = \frac{\log_{10} x}{\log_{10} b}"),
   ("Swap base", r"\log_b a = \frac{1}{\log_a b}"),
   ("Base 10 and e", r"\ln x \approx 2.3026\,\log_{10} x,\quad \log_{10} x \approx 0.4343\,\ln x"),
  ]],
  ["Exponent rules", [
   ("Product", r"b^x b^y = b^{x+y}"),
   ("Quotient", r"\frac{b^x}{b^y} = b^{x-y}"),
   ("Power", r"(b^x)^y = b^{xy},\quad (ab)^x = a^x b^x"),
   ("Zero and negative", r"b^0 = 1,\quad b^{-x} = \frac{1}{b^x}"),
   ("Any base as e", r"b^x = e^{x\ln b}"),
   ("Complex exponential", r"\ln\!\left(re^{j\theta}\right) = \ln r + j\theta"),
  ]],
  ["Decibels and nepers", [
   ("Power ratio", r"G_{\text{dB}} = 10\log_{10}\frac{P_2}{P_1}"),
   ("Voltage or field ratio", r"G_{\text{dB}} = 20\log_{10}\frac{|V_2|}{|V_1|}"),
   ("Back from dB", r"\frac{P_2}{P_1} = 10^{G/10},\quad \frac{|V_2|}{|V_1|} = 10^{G/20}"),
   ("Common values", r"3\ \text{dB} \approx 2\times,\quad 10\ \text{dB} = 10\times,\quad 20\ \text{dB} = 100\times \text{ in power}"),
   ("Nepers", r"\text{Np} = \ln\frac{|V_2|}{|V_1|},\quad 1\ \text{Np} = 8.686\ \text{dB}"),
   ("Attenuation", r"e^{-\alpha z}:\quad \text{loss in dB} = 8.686\,\alpha z"),
   ("Return loss", r"RL = -20\log_{10}|\Gamma|\ \text{dB}"),
  ]],
  ["Calculus of logs and exponentials", [
   ("Derivatives", r"\frac{d}{dx}\ln x = \frac{1}{x},\quad \frac{d}{dx}\log_b x = \frac{1}{x\ln b},\quad \frac{d}{dx}b^x = b^x\ln b"),
   ("Log differentiation", r"\frac{d}{dx}\ln f(x) = \frac{f'(x)}{f(x)}"),
   ("Integrals", r"\int \frac{dx}{x} = \ln|x|,\quad \int e^{ax}dx = \frac{e^{ax}}{a},\quad \int b^x dx = \frac{b^x}{\ln b}"),
   ("Limits", r"\lim_{x\to\infty}\frac{\ln x}{x} = 0,\quad \lim_{n\to\infty}\left(1+\frac{1}{n}\right)^n = e"),
  ]],
 ]]

def merge(*parts):
    """Combine several tables' sets into one, prefixing keys so they stay unique."""
    out = {}
    for prefix, sets in parts:
        for k, v in sets.items():
            out[prefix + k] = v
    return out

# One table widget per group (see content/topics.json); each is listed under every topic of its group.
TABLES = {
 "mathtable": {"title": "Math tables", "topics": ["trig", "calculus", "vectors"],
   "lead": r"Trig values and identities, geometry, logarithms and decibels, derivatives and integrals (including the ones that keep showing up in EM problems), and vector calculus in all three coordinate systems. Here $a$ and $b$ are constants, and every indefinite integral gets its own $+\,C$.",
   "sets": merge(("t", TRIG), ("c", CALC), ("v", VEC))},
 "tltable": {"title": "Wave and transmission line tables", "topics": ["phasors", "tline", "reflection", "smith", "matching", "transients"],
   "lead": "Phasors and wave relations, line parameters for coax, two-wire and parallel-plate lines, input impedance, reflection, the Smith chart, matching and transients.",
   "sets": merge(("p", PHASOR), ("l", TL))},
 "estable": {"title": "Electrostatics and current tables", "topics": ["electrostatics", "conductors"],
   "lead": "Fields of standard charge distributions, capacitances, boundary conditions, constants and permittivities, and current, resistance and conductivities.",
   "sets": merge(("e", ES), ("c", COND))},
 "mstable": {"title": "Magnetics and induction tables", "topics": ["magnetostatics", "time-varying"],
   "lead": "Fields of standard current distributions, forces, inductances and permeabilities, then Maxwell's equations, induction, displacement current and general boundary conditions.",
   "sets": merge(("m", MS), ("t", TV))},
 "pwtable": {"title": "Plane wave tables", "topics": ["plane-waves", "polarization", "boundaries"],
   "lead": "Plane waves in lossless and lossy media, skin depth and power density, polarization, and reflection and refraction at normal and oblique incidence.",
   "sets": merge(("w", PW), ("p", POL), ("b", BND))},
}
