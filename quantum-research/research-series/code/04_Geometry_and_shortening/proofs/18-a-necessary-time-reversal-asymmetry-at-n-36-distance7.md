# A necessary time-reversal asymmetry at n=36, distance7

Let P be a rank-two projector in Sym^36(C²) detecting spin tensors through rank6. Write θ(P)=ΘPΘ⁻¹ for physical spin time reversal, and use the normalized intrinsic enumerators

    a_r=(37/4) ||P_r||_HS²,  r=0,…,36.

They obey a≥0, a0=1, Σa=37/2, H a≥0 with H=2M−I and equality in rows1,…,6, and the established shadow inequalities S a≥0, S_rk=(−1)^k M_rk.

The exact certificate the accompanying calculation uses equality rows

    E=[e0; ones; H1;…;H6; e1;e3;…;e35]

and inequality rows

    G=[I0;…;I36; H7;…;H36; S0;…;S36].

Its rational y,z have z≥0. Define r=Eᵀy−Gᵀz and c=bᵀy, with b=(1,37/2,0,…,0). Exact Fraction arithmetic gives

    c=−3999999999999/4000000000000,
    ||r||∞=877852317025876339663/
              1627910333160530510000000000000,
    U=c+(37/2)||r||∞
      =−43997576132969072092918853611/
          43997576571906230000000000000 <0.

If all odd a_r vanished, E a=b and G a≥0 would imply c=z·Ga+r·a≥−(37/2)||r||∞, contradicting U<0. Since θ acts by (−1)^r on tensor rank r, θ(P)=P would make every odd a_r vanish. Thus **no time-reversal-invariant rank-two n36,d7 code exists**.

For a general code, keep the odd rows on the left rather than setting them to zero. The same identity yields

    Σ_(r odd) y_r a_r ≥−U.

The largest positive odd-row multiplier is

    y_max=93639809855219/10000000000000.

Since a_r≥0,

    Σ_(r odd) a_r ≥ −U/y_max
      =43997576132969072092918853611/
         411992470428373758135914411437
      >0.106792185.

The exact identity

    ||P−θ(P)||_HS²=(16/37)Σ_(r odd)a_r,
    Tr(P θ(P))=2−(8/37)Σ_(r odd)a_r

therefore gives

    Tr(P θ(P)) ≤30135462202635905525314315617450/
                   15243721405849829051028833223169
                <1.976909798.

In particular a hypothetical n36 code must be a definite distance from the time-reversal-fixed locus, not merely an infinitesimal symmetry breaking. For any θ-invariant projector Q, the triangle inequality gives ||P−Q||_HS≥||P−θ(P)||_HS/2.

**Scope distinction:** θ-invariant is not synonymous with having real Dicke-basis amplitudes. Realness alone does not impose the mirror/sign transformation in Θ. This certificate cannot exclude all real codes, all complex codes, or n35 codes. The time-reversal-restricted scalar LP is numerically feasible at n35 and at the known37 control; no exact feasibility claim is inferred from those solver outputs.

Its JSON matches every exact bound.
