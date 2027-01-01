# Phase 175 | Radiation from a moving winding

Use [161](phase161-equations.md) with rationalized Maxwell units,
$\ell=|g|/(4\pi f)$, $x=r/\ell$ and $\tau=t/\ell$. Write the physical
source as $g(\rho,\mathbf j)/\ell^3$. Assume no incident or independent
free electromagnetic waves.

## Exact spherical selection rule

For $U=(\cos F,\hat x\sin F)$ with arbitrary regular $F(x,\tau)$
the conserved volume current gives

$$
4\pi x^2\rho=\partial_x q,\quad
4\pi x^2\mathbf j=-\hat x\partial_\tau q,\quad
q=1-(F-\sin F\cos F)/\pi.
$$

The endpoints fix the total charge. Gauss and Ampere equations are
both solved by $\mathbf E=g q\hat x/(4\pi\ell^2 x^2)$ and
$\mathbf B=0$. The electromagnetic Poynting vector vanishes pointwise.
The changing electric energy exchanges work locally with the source.
Equivalently a rotationally covariant radial vector has Fourier
transform parallel to its wave vector. Its projection onto either
photon polarization vanishes at every frequency including harmonics.

The sigma field has a different angular structure. Each asymptotic
component is proportional to $\hat x^a$, giving orbital angular
momentum one combined with the internal triplet to form a singlet
under simultaneous rotations. For $F=A(\tau-x)/x+O(x^{-2})$ the
integrated outgoing sigma flux is
$-4\pi f^2 x^2 F_\tau F_x\to4\pi f^2(A')^2$.
This channel can carry energy at fixed total winding. No asymptotic
charge flux survives for a localized pulse with this falloff.

The photon alone has no transverse angular momentum zero multipole.
A photon accompanied by a sigma excitation with the same nonzero
total angular momentum can combine to a singlet. For example an
orbital s wave of the pseudoscalar triplet has diagonal angular
momentum one and negative parity, compatible with an electric dipole
photon for an even initial state. Symmetry permission does not furnish
a matrix element. This assumes a spherical core left in the same
symmetry sector, before quantization of rotations or recoil.

## Positive controls on the stationary sphere

Move each background point $\mathbf x$ by the real part of
$\epsilon e^{-ik\tau}\mathbf d$, with
$\mathbf d=w(x)B\mathbf x$ and $w=1/(1+x^2)$. Transport U by the
inverse map. The topological three-form is transported with it, so
the linear density and current amplitudes are

$$
\delta\rho=-\epsilon\nabla\cdot(\rho_0\mathbf d),\qquad
\mathbf j=-ik\epsilon\rho_0\mathbf d.
$$

This conserves total charge. The map is smooth and invertible for
sufficiently small amplitude. It specifies a source motion without
solving the angular equations of motion. In observation direction n
the spatial transform at wave vector $k\mathbf n$ is

$$
\widetilde{\mathbf j}=-\epsilon k I(k) B\mathbf n,\qquad
I(k)=\int_0^\infty x w(x) j_1(kx)\,dq_0(x).
$$

This follows by integrating $\hat x e^{-ik\mathbf n\cdot\mathbf x}$
over solid angle. The spherical Bessel function retains retardation
across the whole source. The outgoing potential at large physical R
is $g\widetilde{\mathbf j}e^{ik(R-t)/\ell}/(4\pi R)$.
The transverse electric field brings a factor $ik/\ell$ and the
cycle average a factor 1/2, as in the
[far-field construction](https://galileoandeinstein.phys.virginia.edu/Elec_Mag/16_7420/Lectures/16_7420_07_Radiating_Systems.pdf).
Thus

$$
\frac{\ell^2}{g^2\epsilon^2}\frac{d\bar P}{d\Omega}
=\frac{k^4 I(k)^2}{32\pi^2}|\mathbf n\times B\mathbf n|^2.
$$

With $u=\cos\theta$ the identity gives zero, the generator
$B\mathbf x=\hat z\times\mathbf x$ gives $1-u^2$ (magnetic dipole),
and diag$(-1/2,-1/2,1)$ gives $9u^2(1-u^2)/4$ (electric quadrupole).
After angular integration the respective multipliers of $k^4 I^2$
are 0, $1/(12\pi)$ and $3/(80\pi)$. Different B normalizations
correspond to different displacements and stored energies.

## Checks

The [script](../scripts/phase175.py) integrates on $y=\log x$,
$h=w\,dq_0/dy$. At observation along z, the transformed density
divided by amplitude is the integral over y of $-h'j_0$ for breathing
and $(h'-3h)j_2$ for the quadrupole, by applying the divergence above
and integrating over source angles. Both must equal $-k I$ by
continuity. Rotation has zero density change. We also integrate
$u\sin(kxu)/2$ directly over $[-1,1]$ to check $j_1$ and integrate
the transverse projection numerically. As $k\to0$,
$I/k\to\int x^2 w\,dq_0/3$ and power at fixed displacement scales
as $k^6$. Energy per period is $2\pi\ell\bar P/k$.
