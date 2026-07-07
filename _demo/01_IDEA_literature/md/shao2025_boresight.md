JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

1 

# Prescribed-Time Boresight Control of Spacecraft Under Pointing Constraints 

Xiaodong Shao, _Member, IEEE,_ Haoyang Yang, _Member, IEEE,_ Haoran Li, Zongyu Zuo, _Senior Member, IEEE,_ Jose Guadalupe Romero, _Member, IEEE,_ and Qinglei Hu _Senior Member, IEEE_ 

_**Abstract**_ **—This article proposes an integrated boresight guidance and control (IBGC) scheme to address the boresight reorientation problem of spacecraft under temporal and pointing constraints. A** _C_[1] **continuous, saturated prescribed-time adjustment (PPTA) function is presented, along with the establishment of a practical prescribed-time stability criterion. Utilizing the time scale transformation technique and the PPTA function, we propose a prescribed-time guidance law that guides the boresight vector from almost any initial orientation in free space to a small neighborhood of the goal orientation within a preassigned time, while avoiding all forbidden zones augmented with safety margins. Subsequently, a prescribed-time disturbance observer (PTDO) is derived to reconstruct the external disturbances. By leveraging barrier and PPTA functions, a PTDO-based reduced-attitude tracking controller is developed, which ensures prescribed-time boresight tracking within a “safe tube”. By judiciously setting the safety margins, settling times, and safe tube for the guidance and control laws, the proposed IBGC scheme achieves pointing-constrained boresight reorientation within a required task completion time. Simulation and experimental results demonstrate the efficacy of the proposed IBGC scheme.** 

_**Index Terms**_ **—Reduced attitude, prescribed-time control, disturbance observer, pointing constraints.** 

## I. INTRODUCTION 

**R** EORIENTINGloads (e.g., telescopes, cameras, and star trackers) towardthe boresight axis of light-sensitive paya specified direction is an essential function of many spacecraft. Extensive research has explored three-axis attitude control techniques applicable to spacecraft boresight reorientation [1]–[4] (just to name a few). Most existing studies formulate the attitude control problem within the framework of Special Orthogonal Group _SO_ (3), or utilizing various attitude parameterizations that can be Euclidean, such as Euler angles and Rodrigues parameters defined in R[3] , or non-Euclidean, such as unit quaternions defined on the three-sphere S[3] . These attitude representations necessitate knowledge of the spacecraft’s full attitude. However, in pointing applications, rotations about the body-fixed boresight axis are usually irrelevant, rendering full attitude information unnecessary. Motivated by this fact, Bullo 

X. Shao, Z. Zuo, and Q. Hu are with the School of Automation Science and Electrical Engineering, Beihang University, Beijing 100191, China (E-mail: xdshao sasee@buaa.edu.cn; zzybobby@buaa.edu.cn; huql buaa@buaa.edu.cn). 

Haoyang Yang is with the Department of Aeronautical and Aviation Engineering, The Hong Kong Polytechnic University, Hong Kong, SAR 999077, China (E-mail: haoyang.yang@polyu.edu.hk). 

H. Li is with the International Innovation Institute, Beihang University, Hangzhou 311115, China (E-mail: haoranli@buaa.edu.cn). 

J. G. Romero is with the Departamento Acad´emico de Ingenier´ıa El´ectrica y Electr´onica, Instituto Tecnol´ogico Aut´onomo de M´exico (ITAM), Mexico City, Mexico (E-mail: jose.romerovelazquez@itam.mx). 

et al. [5] introduced the reduced-attitude representation on the unit 2-sphere S[2] to address the boresight reorientation problem. This solution requires only a single boresight vector and three-axis angular velocity measurements. Chaturvedi et al. [6] proposed a simple proportional-derivative (PD) controller for reduced-attitude stabilization of rigid bodies. Pong and Miller [7] presented reduced-attitude guidance and control laws to achieve pointing, tracking, and searching tasks. 

In pointing applications – whether for target pointing, inertial stabilization, or interplanetary missions – spacecraft are typically required to protect onboard light-sensitive payloads from direct exposure to bright objects (e.g., the Sun or the illuminated sides of the Earth) to avoid functional damage [8]. For example, the James Webb Space Telescope (JWST) must ensure that its infrared instruments avoid direct exposure to the Sun, a critical requirement for maintaining a low-temperature condition necessary for high-precision spectral observations. This requirement imposes pointing constraints on the boresight control, which can be mathematically described as a keepout cone centered on the direction of the forbidden zone. Existing solutions to the pointing-constrained boresight control problem can generally be classified into two categories: artificial potential function (APF)-based methods [9]–[11] and path planning methods [12]–[14]. The APF-based methods, comprising an attractive potential for motion-to-go and a repulsive potential for pointing avoidance, can generate analytical control laws that are both computationally efficient and easy to implement. Hu et al. [15] and Shao et al. [16] designed two APF-based reduced-attitude control approaches for spacecraft boresight tracking and reorientation, explicitly accounting for pointing and angular velocity constraints. Recently, Liu et al. [17] addressed the reduced-attitude boresight control problem under elliptical pointing constraints, employing the navigation function – a specialized form of APFs. As is well known, the APF-based methods are prone to the local minima problem, which may cause the boresight vector to get trapped in a local minimum, thereby hindering global convergence to the desired orientation. Although the planning methods are free from local minima, they tend to be computationally intensive and demand substantial computing and storage resources. 

Nearly all of the aforementioned attitude control approaches achieve only asymptotic convergence of the boresight vector to the desired orientation as time approaches infinity. This is inadequate for time-critical spacecraft reorientation missions, which must be completed within a specified finite time window. Finite/fixed-time control techniques can enable system states to converge to zero within a finite time upper bounded by 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

2 

a computable value [18], offering effective solutions for timecritical boresight control problems. Various finite/fixed-time control approaches have been reported for spacecraft attitude stabilization or tracking, incorporating techniques such as sliding mode control and backstepping control (see, indicatively, [19]–[21]). In particular, Li et al. [21] designed a fixed-time attitude controller to achieve pointing-constrained spacecraft reorientation, by constructing a novel APF-based sliding mode variable. A significant drawback of finite/fixed-time control is that the upper bound on settling time is often overestimated, resulting in unnecessarily large control efforts. Recently, a new finite-time control paradigm, known as prescribed-time control, has been proposed, which allows designers to arbitrarily specify the convergence time in advance. In [22], a continuous sliding mode controller was developed to achieve predefinedtime stabilization of robotic manipulators. Yucelen et al. [23] provided an alternative approach for the design of prescribedtime control by introducing a time scale transformation (TST) function. It is noteworthy that TST functions introduce a timevarying gain into the prescribed-time control law, referred to as prescribed-time adjustment (PTA) function [24]. The PTA function tends to infinity as time approaches the prescribed settling time, which inevitably causes a singularity problem. The lead switching strategy has been widely used to avoid the potential singularity (e.g., see [25]–[27]). However, this results in a PTA function that is either discontinuous or continuous but not differentiable, limiting its application to the prescribedtime control for high-order systems. These existing prescribedtime control methods, on the other hand, lack the capability to handle pointing constraints. 

To the best of the authors’ knowledge, no existing results achieve boresight reorientation of spacecraft under temporal and pointing constraints. To bridge this gap, we propose an integrated boresight guidance and control (IBGC) scheme, using a newly-constructed PTA function. By judiciously setting the safety margins, settling times, and “safe tube” for the guidance and control laws, the proposed IBGC scheme ensures that the boresight vector converges to a small neighborhood of the desired orientation within a required task completion time, while avoiding all forbidden pointing zones. The proposed method is validated through simulation and experimental results. The main contributions of this article are three-fold: 

- 1) A _C_[1] continuous, saturated PTA (termed PPTA) function is designed and incorporated into the IBGC framework to achieve prescribed-time boresight control, while a sufficient condition (i.e., Lemma 1) for practical prescribedtime stability is established in the Lyapunov sense. This function, along with Lemma 1, can be readily applied to the design of observers, estimators, and controllers with practical prescribed-time convergence. 

- 2) An APF-based boresight guidance law is proposed, utilizing the TST technique recently introduced in [23] and the newly-constructed PPTA function. This guidance law generates a smooth reference trajectory that, starting from almost any initial orientation in free space, converges to a small neighborhood of the desired orientation within a prescribed time, while avoiding all forbidden 

pointing zones augmented by safety margins. 

- 3) A PPTA function-based prescribed-time disturbance observer (PTDO) is developed to reconstruct external disturbances. Then, by leveraging barrier and PPTA functions, a PTDO-based reduced-attitude controller is proposed for boresight tracking. The resulting controller ensures practical prescribed-time convergence of attitude and angular velocity tracking errors, while maintaining the attitude error within a predefined “safe tube”, even in the presence of external disturbances. 

The remainder of this article is organized as follows. Section II presents a novel PPTA function, outlines the mathematical preliminaries, and formulates the boresight reorientation problem. In Section III, an IBGC scheme is proposed, accompanied by detailed designs and analyses of prescribed-time boresight guidance and control laws. Sections IV and V provide simulation and experimental results, respectively, to demonstrate the efficacy of the proposed method. Finally, Section VI concludes the article and outlines directions for future work. 

## II. PRELIMINARIES AND PROBLEM FORMULATION 

## _A. Notations_ 

Throughout the paper, _**I** n_ is the _n × n_ identity matrix, and _∥·∥_ denotes the 2-norm of a vector or the induced matrix norm. The special orthogonal group is denoted by _SO_ (3) := _{_ _**R** ∈_ R[3] _[×]_[3] _|_ _**R**[⊤]_ _**R**_ = _**I**_ 3 _,_ det( _**R**_ ) = 1 _}_ . The unit 2-sphere, defined as S[2] := _{_ _**x** ∈_ R[3] _| ∥_ _**x** ∥_ = 1 _}_ , is a 2-dimensional manifold embedded in R[3] . We denote by dS2( _**x** ,_ _**y**_ ) := arccos( _**x**[⊤]_ _**y**_ ) the geodesic distance between any two points _**x** ,_ _**y** ∈_ S[2] . The geodesic distance from a vector _**x** ∈_ S[2] to a non-empty set _A_ is defined as d _A_ ( _**x**_ ) := inf _{_ dS2( _**x** ,_ _**y**_ ) _|_ _**y** ∈A}_ . The cross product operator [ _·_ ] _×_ : R[3] _→_ R[3] _[×]_[3] is defined such that [ _**x**_ ] _×_ _**y**_ = _**x** ×_ _**y**_ for any _**x** ,_ _**y** ∈_ R[3] , which complies with the following properties: 

**==> picture [185 x 44] intentionally omitted <==**

for any _**y** ,_ _**z** ∈_ R[3] and any _**R** ∈ SO_ (3). In particular, when _**y** ∈_ S[2] , it follows that 

**==> picture [143 x 12] intentionally omitted <==**

## _B. A New PTA Function_ 

_Definition 1:_ [28] Consider the following system: 

**==> picture [190 x 11] intentionally omitted <==**

where _**f**_ : R[+] _×_ R _[n] →_ R _[n]_ is a piecewise continuous in _t_ and locally Lipschitz in _**y**_ . Let the solution of (1) be _**y**_ ( _t_ ; _**y**_ 0) with _**y**_ 0 := _**y**_ (0). If the origin _**y**_ = **0** of (1) is Lyapunov stable, and there exists a constant _T >_ 0 such that 

**==> picture [181 x 11] intentionally omitted <==**

then the origin of (1) is prescribed-time stable (PTS). Furthermore, if there exist _ε >_ 0 and _T >_ 0 such that 

**==> picture [186 x 11] intentionally omitted <==**

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

3 

then the origin of (1) is termed practical prescribed-time stable (PPTS). If (2) or (3) hold for all _**y**_ 0 _∈_ R _[n]_ , then the origin of (1) is globally PTS or globally PPTS. 

_Definition 2:_ A smooth function _η_ : [0 _, ∞_ ) _→_ [0 _, T_ ) is called a time scale transformation (TST) function if: 

1) it is strictly increasing; 

2) it is s.t. _η_ (0) = 0 and _η[′]_ (0) = 1; 

3) it is s.t. lim _s→∞ η_ ( _s_ ) = _T_ and lim _s→∞ η[′]_ ( _s_ ) = 0. 

In fact, a TST function _η_ ( _s_ ) can transform the infinite-time interval _s ∈_ [0 _, ∞_ ) into a finite time interval _t ∈_ [0 _, T_ ). A typical choice of _η_ ( _s_ ) is as follows: 

**==> picture [169 x 13] intentionally omitted <==**

Let _η[′]_ ( _s_ ) := _dη_ ( _s_ ) _/ds_ and define a prescribed-time adjustment (PTA) function _µp_ : R _≥_ 0 _→_ R _>_ 0 as 

**==> picture [225 x 24] intentionally omitted <==**

which satisfies that _µp_ (0) = 1 and lim _t→T − µp_ ( _t_ ) = _∞_ . 

It is noteworthy that the prescribed-time controllers utilizing the PTA gain _µp_ ( _t_ ) cannot be practically implemented due to the unbounded nature of _µp_ ( _t_ ) as _t → T_ . The commonly-used lead switching approach (e.g., see [25]–[27]) ensures that the PTA function is well-defined for all _t ≥_ 0, as described by 

**==> picture [168 x 31] intentionally omitted <==**

where _T[∗] ∈_ (0 _, T_ ] is a switching time. However, this leads to a discontinuous PTA function, limiting its application in the design of prescribed-time controllers for second- or higherorder systems, since these typically require the PTA function to be at least _C_[1] continuous. To address these issues, we propose a _C_[1] continuous, saturated PTA function, referred to as PPTA function, defined as follows: 

**==> picture [211 x 50] intentionally omitted <==**

with 

**==> picture [147 x 25] intentionally omitted <==**

_Property 1:_ The newly-constructed PPTA function _µ_ ( _t_ ) satisfies the following properties: 

1) it is _C_[1] continuous and bounded on _t ∈_ [0 _, ∞_ ); 

2) it is monotonically increasing on _t ∈_ [0 _, T_ ]; 

- 3) its initial value satisfies _µ_ (0) = 1; 

4) for all _t ≥ T_ , _µ_ ( _t_ ) = �1 + _π_[2] � _T −TT[∗]_[.] 

The properties of _µ_ ( _t_ ) described above are straightforward and can be clearly seen in Fig. 1. In the following, we establish a sufficient condition for PPTS of the system’s origin. 

_Lemma 1:_ Consider the nonlinear system described by (1). Suppose there are _C_[1] continuous, positive definite function _V_ ( _**y**_ ), defined on a neighborhood U _⊂_ R _[n]_ of the origin, and real numbers _α >_ 1 _/T_ and _β ≥_ 0, such that 

**==> picture [200 x 12] intentionally omitted <==**

**==> picture [241 x 108] intentionally omitted <==**

Fig. 1. Time history of _µ_ ( _t_ ): (a) the left subfigure illustrates a special case of _µ_ ( _t_ ) with _T[∗]_ = 50 and _T_ = 60; (b) the right subfigure depicts the time histories of _µ_ ( _t_ ) for different values of _T[∗]_ . 

where _µ_ ( _t_ ) is a PPTA function defined in (6). Then, the origin of (1) is locally PPTS, and the solution of (1) converges to the following set within the prescribed time _T[∗]_ : 

**==> picture [208 x 11] intentionally omitted <==**

where _v_ 1 and _v_ 2 are given by 

**==> picture [227 x 28] intentionally omitted <==**

with _V_ 0 := _V_ ( _**y**_ 0) and 

**==> picture [199 x 31] intentionally omitted <==**

By choosing _α_ and _T[∗]_ such that _T − T[∗] ≪ αT −_ 1, the set Ω can be arbitrarily reduced by increasing _T[∗]_ closer to _T_ . If U = R _[n]_ and _V_ ( _**y**_ ) is radially unbounded, then the origin of (1) is globally PPTS. 

_Proof_ . The proof is relegated to Appendix A. ■ 

_Remark 1:_ The PPTA function _µ_ ( _t_ ), along with Lemma 1, can be used to design prescribed-time state/disturbance observers, parameter estimators, and tracking controllers. Note that designing prescribed-time controllers for _n_ -order systems typically requires the PPTA function to be _C[n][−]_[1] continuous. This limits the direct application of _µ_ ( _t_ ) to high-order systems, as it is only _C_[1] continuous. In such cases, the dynamic surface control approach presented in [29] can be used in conjunction with backstepping control. Additionally, while a higher value of _µ_ ( _t_ ) on _t ∈_ [ _T[∗] , ∞_ ) is instrumental for reducing the steadystate error bound, this may excite unmodeled high-frequency dynamics in practice, potentially leading to instability of the closed system. Therefore, for a prescribed time _T_ , one should select an appropriate _T[∗]_ to strike a balance between control accuracy and system stability. 

## _C. Problem Formulation_ 

Denote by _**R** ∈ SO_ (3) and _**ω** ∈_ R[3] the attitude and angular velocity of the body-fixed frame _B_ of a spacecraft with respect to (w.r.t.) an inertial frame _N_ , expressed in _B_ . The spacecraft attitude dynamics are described by ˙ _**R**_ = _**R**_ [ _**ω**_ ] _×_ (10) _**J ω**_ ˙ = [ _**Jω**_ ] _×_ _**ω**_ + _**u**_ + _**d**_ (11) 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

4 

where _**J**_ = _**J**[⊤] ∈_ R[3] _[×]_[3] is the positive-definite inertia matrix of spacecraft, while _**u** ∈_ R[3] and _**d** ∈_ R[3] denote the control and disturbance torques, respectively. Let _**b** ∈_ S[2] be the boresight vector of an onboard sensitive payload (e.g., telescope, camera or other instruments) resolved in the frame _B_ . We disregard the rotation about this axis and express it in the frame _N_ as _**x**_ := _**Rb** ∈_ S[2] . The kinematics of _**x**_ is expressed as 

**==> picture [150 x 11] intentionally omitted <==**

where **Ω** := _**Rω**_ is the angular velocity expressed in _N_ . For any ( _**x** ,_ **Ω** ) _∈_ S[2] _×_ R[3] , [ **Ω** ] _×_ _**x** ∈_ **T** _**x**_ S[2] , indicating that _**x** ∈_ S[2] always holds under the driftless kinematics (12). 

_Assumption 1:_ The disturbance torque _**d**_ is differentiable and bounded, and there exists an unknown constant _dm >_ 0 such that _∥_ _**d**_[˙] _∥≤ dm_ . 

**==> picture [171 x 148] intentionally omitted <==**

**----- Start of picture text -----**<br>
Desired orientation<br>Forbidden zone<br>Unwanted object 2<br>Unwanted object 1<br>Sensitive payload<br>Boresight vector<br>Unwanted object  i<br>Spacecraft orbit<br>**----- End of picture text -----**<br>


Fig. 2. Illustration of boresight pointing constraints. 

During the boresight reorientation, it is necessary to ensure that the boresight axis of the on-board sensitive payload avoids bright objects, such as the Sun or the illuminated sides of the Earth and Moon. Suppose that there are _m ≥_ 1 bright objects that the sensitive payload should avoid, resulting in _m_ coneshaped forbidden pointing zones, as illustrated in Fig. 2. The forbidden pointing constraints can be described in the inertial frame _N_ as follows: 

**==> picture [227 x 12] intentionally omitted <==**

where _**f** i ∈_ S[2] and _θi ∈_ (0 _, π/_ 2) denote the center axis and half-angle of the _i_ -th forbidden pointing cone, respectively. Note that _P_ 0 is a virtual forbidden zone around the antipodal point of the desired orientation _**x**[∗]_ (i.e., _**f**_ 0 = _−_ _**x**[∗]_ ). This zone is introduced to prevent _**x**_ from converging to the undesired equilibrium _−_ _**x**[∗]_ under a continuous controller. Then, the free space of the boresight vector _**x**_ is 

**==> picture [227 x 29] intentionally omitted <==**

To ensure that the boresight vector _**x**_ can fit freely between any of the forbidden zones, we make the following “isolated” constraint assumption: 

_Assumption 2:_ The forbidden pointing zones are separated from each other by a clearance of at least 

**==> picture [180 x 11] intentionally omitted <==**

where _ι ∈_ (0 _, π/_ 2) is a constant. 

The problem to be addressed is summarized below: 

_Problem 1:_ Consider the spacecraft attitude dynamics given by (10) and (11) under Assumption 1, and suppose that the forbidden zones _Pi_ , _i ∈_ I satisfy Assumption 2. The control objective is to develop a controller _**u**_ that guides the boresight vector _**x**_ from an initial pointing _**x**_ (0) _∈F_ to the goal pointing _**x**[∗] ∈F_ (motion to goal) within a designer-specified time _T_ , while ensuring that _**x**_ remains within the free space _F_ at all times (forbidden pointing avoidance), despite the presence of inertia uncertainties. 

## III. MAIN RESULTS 

In this section, an IBGC scheme that incorporates the PPTA function, defined in (6), is proposed to address Problem 1. The block diagram of this scheme is shown in Fig.3, where the guidance module accounts for generating a smooth reference trajectory _**x** r_ with pointing avoidance and practical prescribedtime convergence. While in the control module, a PTDO-based reduced-attitude controller is developed to achieve prescribedtime boresight tracking within a predefined “safe tube”, with a radius no larger than the safety margin, even in the presence of external disturbances. In this context, the boresight vector _**x**_ will converge to _**x**[∗]_ within a required task completion time, while avoiding all forbidden zones. 

**==> picture [241 x 87] intentionally omitted <==**

**----- Start of picture text -----**<br>
Pointing constraints Tube constraint Disturbances<br>Prescribed-time  Prescribed-time   Spacecraft<br>guidance law tracking controller dynamics<br>Baseline<br> guidance law Prescribed-time<br>disturbance observer<br>Guidance module Control module<br>**----- End of picture text -----**<br>


Fig. 3. Block diagram of the proposed IBGC scheme. 

## _A. Prescribed-Time Boresight Guidance_ 

Before proceeding, let _**x** r ∈_ S[2] and **Ω** _r ∈_ R[3] denote, respectively, the reference boresight vector and angular velocity resolved in the inertial frame. As per (12), the kinematics of _**x** r_ is expressed as 

**==> picture [157 x 11] intentionally omitted <==**

with _**x** r_ (0) = _**x**_ (0) and **Ω** _r_ (0) = **Ω** (0). 

To enhance safety, a safety margin of size _ϵ < ι_ is defined around each forbidden zone _Pi_ , leading to _m_ + 1 augmented forbidden zones 

**==> picture [179 x 12] intentionally omitted <==**

and an eroded free space _Fϵ_ := S[2] _\_[�] _[m] i_ =0 _[P] i[ϵ]_[.][Furthermore,] an influence area is introduced for _Pi_ , defined as _Ii_ := _{_ _**x** ∈_ S[2] _|_ d _Pi_ ( _**x**_ ) _≤ ϵ[∗] }_ with 

**==> picture [159 x 10] intentionally omitted <==**

Bearing Assumption 2 and (14) in mind, the influence regions of different pointing constraints do not overlap. Thus, there is 

5 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

at most one forbidden pointing zone that can activate pointing avoidance at any given time. Note that _ϵ[∗]_ should be chosen such that _**x**[∗]_ lies outside the influence regions of all forbidden pointing constraints _Pi_ , _i ∈_ I. As a stepping stone, we propose a baseline boresight guidance law that asymptotically guides _**x** r_ toward the goal _**x**[∗]_ (motion to goal) from almost all initial orientations _**x** r_ (0) _∈Fϵ_ , while ensuring forward invariance of the free space _Fϵ_ (forbidden pointing avoidance). Consider the following APF _U_ : _Fε →_ R[+] 

To achieve prescribed-time boresight guidance, inspired by [30], we propose a prescribed-time guidance law by incorporating a PPTA function _µg_ ( _t_ ) with design parameters _Tg_ and _Tg[∗]_[into][the][baseline][law][(17)] 

**==> picture [192 x 12] intentionally omitted <==**

As _**h**_ ( _**x** r_ ) is smooth and _µg_ ( _t_ ) is _C_[1] continuous on _t ∈_ [0 _, ∞_ ), _**h** g_ ( _**x** r, t_ ) is continuously differentiable for all _t ≥_ 0. Now, the kinematic equation (12) is rewritten as 

**==> picture [180 x 11] intentionally omitted <==**

**==> picture [215 x 44] intentionally omitted <==**

_Theorem 2:_ Consider the boresight kinematics described by (12). The extended guidance law **Ω** _r_ = _**h** g_ ( _**x** r, t_ ), as defined in (20), ensures that the boresight vector _**x** r_ converges to a small neighborhood around either the goal point _**x**[∗]_ or an undesired critical point _**c** i_ within the prescribed time _Tg[∗]_[.] _Proof_ . The proof is analyzed over two time intervals [0 _, Tg[∗]_[)] and [ _Tg[∗][,][ ∞]_[)][,][separately.] 

where _ka, kr >_ 0 are constants, and _ϕi_ is a smooth repulsive function given by 

**==> picture [192 x 37] intentionally omitted <==**

(a 1)TSTConsiderfunctiontheinintervalDefinition _t ∈_ 2),[0 _, T_ _**x**_ ¯ _gr[∗]_ ([)] _s_[.] ) :=[Let] _**x**_[us] _r_[define] ( _t_ ) = _**x**[t]_[ :=] _r_ ( _η[ η]_ ( _s_[(] )) _[s]_[)] . Then, the kinematics (21) can be rewritten in a stretched time interval _s ∈_ [0 _, sg_ ) as 

with its gradient given by 

**==> picture [254 x 38] intentionally omitted <==**

**==> picture [207 x 24] intentionally omitted <==**

where _sg_ := _η[−]_[1] ( _Tg[∗]_[)][=] _[−][T][g]_[ln(1] _[ −][T][ ∗] g[/T][g]_[)][is][a][constant.][It] is evident that _sg →_ + _∞_ as _Tg[∗][→][T][g]_[.][With][(5)][and][(21)][in] mind, (22) reduces to 

where _εi_ := cos( _θi_ + _ϵ_ ) and _ε[∗] i_[:=][cos(] _[θ][i]_[ +] _[ ϵ][∗]_[)][.][It][is][easy][to] verify that: 1) _ϕi_ ( _z_ ) is continuously differentiable; 2) _ϕi_ ( _z_ ) is strictly increasing on _z ∈_ [ _ε[∗] i[, ε][i]_[)][,][with][lim] _[z][→][ε] i[ϕ][i]_[(] _[z]_[) = +] _[∞]_ and _ϕi_ ( _z_ ) = 0 for all _z ≤ ε[∗] i_[;][3)] _[∇][ϕ][i]_[(] _[z]_[)][is][continuously] differentiable and _∇ϕi_ ( _z_ ) _≥_ 0 for all _z < εi_ . As _ϕi_ ( _**x**[⊤] r_ _**[f]**[i]_[)] _[ ≥]_ 0 for all _**x**[⊤] r_ _**[f]**[i][<][ε][i]_[,][the][APF] _[U]_[(] _**[x]**[r]_[)][is][positive][definite][on] the practical free space _Fϵ_ , and the equilibrium _**x** r_ = _**x**[∗]_ is the unique global minimum of _U_ ( _**x** r_ ). The gradient of _U_ ( _**x** r_ ) is derived as 

**==> picture [227 x 27] intentionally omitted <==**

where the facts that _µg_ ( _t_ ) = _µp_ ( _t_ ) for all _t ∈_ [0 _, Tg[∗]_[)][and] that _µp_ ( _η_ ( _s_ )) _η[′]_ ( _s_ ) = 1 have been used. As per Definition 2, we have _η_ (0) = 0 and _µp_ (0) = 1, from which it follows that _**x**_ ¯ _r_ (0) = _**x** r_ (0) and _**x**_ ¯ _[′] r_[(0) =] _**[x]**_[˙] _[r]_[(0)][.][Therefore,][the][solution][of] (23) is equivalent to that of the kinematics (18). In Theorem 1, we have demonstrated that the solution of (18) asymptotically converges to the set _{_ _**x**[∗] }_[�] _[m] i_ =1 _[{]_ _**[c]**[i][}]_[, indicating that] _**[x]**_[¯] _[r]_[(] _[s]_[)][ will] converge to a neighborhood of either the desired equilibrium _**x**[∗]_ or an undesired critical point _**c** i_ ( _i ∈_ I _\ {_ 0 _}_ ) within the stretched time interval _s ∈_ [0 _, sg_ ). Moreover, as _sg_ increases (byNotesettingthat _**x** Trg_ ( _[∗] t_ ) =[closer] _**x**_ ¯ _r_ ([to] _s_ ) _[T]_ and _[g]_[),][the] _t →_[neighborhood] _Tg[∗]_[as] _[s][ →][s][g]_[size][.][Then,][decreases.][it][can] be claimed that _**x** r_ ( _t_ ) converges to a neighborhood of either _**x**[∗]_ Theorem 1 reveals thator _**c** i_ within the prescribed _**x**_ ¯ _r_ ( _s_ )time _∈FTϵ_ for all _g[∗]_[.][Furthermore,] _s ∈_ [0 _, sg_ )[inspecting] , allowing us to conclude that _**x** r_ ( _t_ ) remains within the practical free space _Fϵ_ for all _t ∈_ [0 _, Tg[∗]_[)][.][Actually,][the][solution][of][(21)][on] the interval _t ∈_ [0 _, Tg[∗]_[)][follows][the][same][path][as][that][obtained] by the baseline guidance law on _s ∈_ [0 _, sg_ ). 

**==> picture [232 x 28] intentionally omitted <==**

Design the baseline guidance law as 

**==> picture [191 x 12] intentionally omitted <==**

Substituting (17) into (12) yields 

**==> picture [228 x 13] intentionally omitted <==**

_Theorem 1:_ Consider the boresight kinematics described by (12). Suppose that the forbidden constraints _Pi_ , _i ∈_ I satisfy Assumption 2 and that their corresponding safety margin and influence region comply with (14). Then, the baseline guidance law **Ω** _r_ = _**h**_ ( _**x** r_ ) given by (17) guarantees that: 

2) Next, consider the interval _t ∈_ [ _Tg[∗][,][ ∞]_[)][.][Since] _[µ][g]_[(] _[t]_[)] _[≥] µp_ ( _Tg[∗]_[)] _[>]_[1][,] _[∀][t][≥][T][ ∗] g_[holds][due][to][Property][1,][the][trajectory] _**x** r_ ( _t_ ), governed by (21), will continuously and asymptotically converge to either the desired equilibrium _**x**[∗]_ or the undesired critical point _**c** i_ , while avoiding all forbidden pointing zones. This is evident from the proof of Theorem 1. Synthesizing the above analyses allow us to conclude The■ orem 2. This completes the proof. ■ 

- 1) The practical free space _Fε_ is forward invariant. 

- 2) The boresight vector _**x** r_ asymptotically converges to the desired equilibrium _**x**[∗]_ or reaches a set of _m_ undesired critical points[�] _[m] i_ =1 _[{]_ _**[c]**[i][}]_[with] _**[c]**[i]_[satisfying] 

**==> picture [187 x 12] intentionally omitted <==**

_Proof_ . The proof is relegated to Appendix B. 

6 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

## _B. Prescribed-Time Boresight Tracking Control_ 

By leveraging barrier and PPTA functions, we here propose a PTDO-based reduced-attitude tracking controller to achieve reference trajectory tracking within a prescribed time _Tc[∗][≤] Tg[∗]_[,][while][ensuring][that][the][boresight][vector] _**[x]**_[remains][within] a fixed-size “safe tube” around the reference trajectory _**x** r_ . To facilitate the subsequent analysis, the reference trajectory _**x** r ∈_ S[2] , governed by (13) with **Ω** _r_ defined in (20), is expressed in the body frame as 

**==> picture [72 x 12] intentionally omitted <==**

## which is the _reduced attitude_ . 

The objective of boresight tracking is to align the boresight vector _**x**_ with the reference trajectory _**x** r_ in the inertial frame. This is equivalent to stabilizing _**σ**_ to the body-fixed boresight vector _**b**_ in the body frame. In the following, we formulate a tracking problem for reduced attitude and define the reducedattitude tracking error in the body frame as 

**==> picture [177 x 27] intentionally omitted <==**

Given the kinematics of (10) and (13), we apply the properties of cross product operator to the time derivative of _σe_ , yielding the reduced-attitude tracking error kinematics 

**==> picture [224 x 43] intentionally omitted <==**

where _**ω** e ∈_ R[3] denotes the angular velocity error expressed in the body frame, defined as 

**==> picture [165 x 13] intentionally omitted <==**

Then, applying (26) gets the error dynamics 

**==> picture [185 x 23] intentionally omitted <==**

with 

**==> picture [235 x 28] intentionally omitted <==**

Here, the augments of _**C**_ and _**G**_ are omitted for brevity. 

A PTDO is designed to reconstruct the disturbance _**d**_ : 

**==> picture [230 x 26] intentionally omitted <==**

**==> picture [170 x 13] intentionally omitted <==**

where _c_ 1 _>_ 0 is a constant; _µc_ ( _t_ ) is a PPTA function defined in (6) with design parameters _Tc_ and _Tc[∗]_[(] _[T][ ∗] c[≤][T][ ∗] g_[);] _**[ p]**[ ∈]_[R][3][is] the internal state of the observer, and _**d**_[ˆ] _∈_ R[3] is the estimated disturbance. Define the estimation error as _**d**_[˜] := _**d** −_ _**d**_[ˆ] . Using (28) and (29), the observation error dynamics is given by 

**==> picture [214 x 31] intentionally omitted <==**

_Theorem 3:_ Consider the reduced-attitude error dynamics described in (27). The PTDO given by (28) and (29) is globally PPTS in the sense that the estimation error _**d**_[˜] remains within the set _∥_ _**d**_[˜] _∥≤ d_[˜] _m_ := max _{dm/c_ 1 _, ∥_ _**d**_[˜] (0) _∥}_ and converges to a small neighborhood of zero within the prescribed time _Tc[∗]_[.] _Proof_ . Consider the Lyapunov function candidate 

**==> picture [152 x 21] intentionally omitted <==**

In view of (30), the time derivative of _Vd_ is 

**==> picture [184 x 13] intentionally omitted <==**

Using Young’s inequality and Assumption 1, we have 

**==> picture [190 x 24] intentionally omitted <==**

wherein we have used the fact that _µc_ ( _t_ ) _≥ µc_ (0) = 1. Then, inserting (33) into (32) yields 

**==> picture [173 x 23] intentionally omitted <==**

from which it is clear that _V_[˙] _d ≤_ 0 if _∥_ _**d**_[˜] _∥≥ dm/c_ 1, indicating that the set _∥_ _**d**_[˜] _∥≤ dm/c_ 1 is attractive and forward invariant. Therefore, _**d**_[˜] ( _t_ ) remains within the set _∥_ _**d**_[˜] _∥≤ d_[˜] _m_ for all _t ≥_ 0. As per Lemma 1, it follows from the first inequality of (34) that the PTDO is globally PPTS, in the sense that _**d**_[˜] converges to a small residual set within the prescribed time _Tce_ . ■ 

In the following, the PTDO is used to design the reducedattitude tracking controller. Since a safety margin of size _ε_ is incorporated into the design of boresight guidance law, if the condition dS2( _**σ**_ ( _t_ ) _,_ _**b**_ ) _< ε_ (equivalent to dS2( _**x**_ ( _t_ ) _,_ _**x** r_ ( _t_ )) _< ε_ ) holds for all _t ≥_ 0, then the inertial-frame boresight vector _**x**_ ( _t_ ) remains outside all forbidden pointing zones. To ensure that dS2( _**σ**_ ( _t_ ) _,_ _**b**_ ) _< ε_ for all _t ≥_ 0, the following constraint is imposed on _σe_ : 

**==> picture [192 x 11] intentionally omitted <==**

This implies that, at each moment, the boresight vector _**x**_ ( _t_ ) is allowed to stay within a conical zone centered around the axis _**x** r_ ( _t_ ), with a half-angle of _ε_ . Unifying all such conical zones along _t_ forms a fixed-size “safe tube” around _**x** r_ ( _t_ ). To deal with this constraint, we define a transformed error 

**==> picture [155 x 24] intentionally omitted <==**

whose governing equation is derived from (25) as 

**==> picture [172 x 23] intentionally omitted <==**

It is evident from (36) that 0 _≤ ξ_ ( _t_ ) _<_ 1 is equivalent to (35), and _ξ_ ( _t_ ) = 0 only when _σe_ ( _t_ ) = 0. Therefore, the boresight tracking problem boils down to achieving practical prescribedtime convergence of _ξ_ ( _t_ ), while ensuring 0 _≤ ξ_ ( _t_ ) _<_ 1 holds for all _t ≥_ 0. 

Let us define _**z**_ := _**ω** e −_ _**ω** c_ , where _**ω** c ∈_ R[3] is a virtual control law to be designed. Consider a barrier function _Vξ_ = ln 1 _−_ 1 _ξ_[.][Taking][its][time][derivative][along][(37)][gets] 

**==> picture [197 x 23] intentionally omitted <==**

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

7 

Design the virtual control law as 

**==> picture [171 x 11] intentionally omitted <==**

where _c_ 2 _>_ 0 is a constant. It is noted that _µc_ ( _t_ ) and _**σ**_ are continuously differentiable, so does _**ω** c_ . Then, substituting (39) into (38), whilst recalling (24), we get 

**==> picture [215 x 53] intentionally omitted <==**

where the fact that 1 + _**b**[⊤]_ _**σ** ≥_ 2 + _ρ_ in the set 0 _≤ ξ_ ( _t_ ) _<_ 1 has been used. 

In view of (11), the time derivative of _**z**_ is derived as 

**==> picture [185 x 10] intentionally omitted <==**

Now design the reduced-attitude control law as 

**==> picture [228 x 25] intentionally omitted <==**

where _c_ 3 _>_ 0 is a constant. Substituting (42) into (41) gets 

**==> picture [197 x 24] intentionally omitted <==**

To facilitate the subsequent analysis, we define the closed-loop error as _**Z**_ := [ _ξ,_ _**z**[⊤] ,_ _**d**_[˜] _[⊤]_ ] _[⊤] ∈_ R[7] . 

_Theorem 4:_ Consider the reduced-attitude dynamics given by (11) and (12) under Assumption 1. The tracking controller (42), along with the PTDO defined by (28) and (29), ensures the following: 

- 1) All closed-loop signals are bounded. 

- 2) The reduced-attitude tracking error _σe_ complies with the constraint defined by (35) at all times. 

- 3) The closed-loop system is PPTS, in the sense that the error vector _**Z**_ converges to a small residual set within the prescribed time _Tc[∗]_[.] 

_Proof_ . Consider the Lyapunov function candidate 

**==> picture [177 x 21] intentionally omitted <==**

Taking the time derivative of _V_ along (34), (40), and (43) gets 

**==> picture [237 x 63] intentionally omitted <==**

where _α_ := min _{c_ 1 _, c_ 2(2+ _ρ_ ) _, λMc_ 3( _**J**_ ) _[}][ >]_[ 0][ with] _[ λ][M]_[(] _**[J]**_[)][ being] 1 1 the maximum eigenvalue of _**J**_ , and _β_ := 2 _c_ 1 _[d] m_[2][+] 2 _c_ 3 _[d]_[˜] _m_[2] _[>]_[ 0][.] From (45), it follows that _V_ is bounded according to Lemma 1. Then, one can conclude that _Vξ_ and all closed-loop signals are bounded. The boundedness of _Vξ_ implies that 0 _≤ ξ_ ( _t_ ) _<_ 1 for all _t ≥_ 0, and consequently, the tracking error _σe_ respects the constraint (35). According to Lemma 1, we conclude from (45) that the error vector _**Z**_ converges to a residual set within the prescribed time _Tc[∗]_[.][In][particular,][the][set][size][can][be][made] arbitrarily small by increasing _Tc[∗]_[closer][to] _[T][c]_[.] ■ 

_Remark 2:_ The proposed PTDO-based tracking controller (42) is capable of tackling inertia uncertainties, by expressing the inertia matrix as _**J**_ = _**J**_ 0 + ∆ _**J**_ , where _**J**_ 0 is the nominal inertia matrix, and ∆ _**J**_ denotes the uncertain components. The system dynamics (27) can then be rewritten as: 

**==> picture [133 x 10] intentionally omitted <==**

where _**C**_ 0 and _**G**_ 0 represent the nominal parts of _**C**_ and _**G**_ , respectively; while _**d** l_ is a lumped disturbance that captures the external disturbance _**d**_ and all unknown terms associated with ∆ _**J**_ . The proposed PTDO can effectively reconstruct _**d** l_ within a prescribed time, as demonstrated by the experimental results in Sec. V. 

_Remark 3:_ Under the proposed IBGC framework, if the tube radius _ρ_ is less than the safety margin _ϵ_ and the controller settling time _Tc[∗]_[does][not][exceed][the][guidance][time] _[T][ ∗] g_[,][then] the boresight vector _**x**_ will converge to a small neighborhood of the desired orientation _**x**[∗]_ within _Tg[∗]_[,][while][avoiding][all] forbidden zones _Pi_ , _i ∈_ I. Therefore, the proposed IBGC scheme achieves pointing-constrained boresight reorientation within a preassigned time tailored to specific task demands, in the presence of external disturbances. 

## IV. ILLUSTRATIVE EXAMPLE 

In this section, a numerical example is provided to show the efficacy of the proposed IBGC scheme. The spacecraft inertia vector is _**J**_ = [20 _,_ 1 _._ 2 _,_ 0 _._ 9; 1 _._ 2 _,_ 17 _,_ 1 _._ 4; 0 _._ 9 _,_ 1 _._ 4 _,_ 15]kg _·_ m[2] . The spacecraft is required to reorient the boresight vector _**x**_ (its expression in the body-fixed frame is _**b**_ = [0 _,_ 0 _,_ 1] _[⊤]_ ) of the onboard light-sensitive telescope from an initial pointing to the desired orientation _**x**[∗]_ = [ _−_ 0 _._ 939 _, −_ 0 _._ 305 _,_ 0 _._ 1589] _[⊤]_ . The disturbance _**d**_ is modeled as 

**==> picture [231 x 37] intentionally omitted <==**

During this maneuver, the boresight vector _**x**_ needs to avoid certain forbidden zones, with parameters listed in Table I. The task completion time is 150 s. 

We begin by verifying the effectiveness of the prescribedtime guidance law **Ω** _r_ = _**h** g_ ( _**x** r, t_ ) in (20), referred to as ‘PPTBG’. For comparison, the baseline guidance law **Ω** _r_ = _**h**_ ( _**x** r_ ) in (17), denoted as ‘APF-BG’, is also simulated. The design parameters are tabulated in Table II. The guidance trajectories starting from a set of initial orientations in the inertial frame are depicted in Fig. 4. As observed, the PPT-BG successfully guides the boresight vector _**x** r_ from various initial orientations to the goal, while avoiding all forbidden zones. Note that the APF-BG follows the same path as the PPT-BG, and thus its trajectory is not shown here. To quantify the alignment, let us define the boresight error as _xs_ := 1 _−_ _**x**[⊤] r_ _**[x]**[∗]_[. The comparison] results of _xs_ and _∥_ **Ω** _r∥_ are depicted in Fig. 5, from which it is evident that the PPT-BG achieves convergence of _**x** s_ to a very small neighborhood of the origin within the prescribed time _Tg[∗]_[= 149 s][,][regardless][of][initial][orientations][(see][the][left] subfigure of Fig. 5(a)). In contrast, the APF-BG only achieves asymptotic error convergence, that is, _**x** r_ converges to zero as time goes to infinity, as shown in the left subfigure of Fig. 5(b); 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

8 

TABLE I 

GEOMETRICAL DETAILS OF FORBIDDEN ZONES. 

|Forbidden|zone|Central axis|Angle|
|---|---|---|---|
|_P_0||**_f_**0 =_−_**_x_**_∗_|_θ_0 = 2_◦_|
|_P_1||**_f_**1 = [0_, −_0_._453_, −_0_._8915]_⊤_|_θ_1 = 25_◦_|
|_P_2||**_f_**2 = [0_, −_0_._951_,_0_._3092]_⊤_|_θ_2 = 25_◦_|
|_P_3||**_f_**3 = [0_._275_,_0_._847_, −_0_._4549]_⊤_|_θ_3 = 20_◦_|
|_P_4||**_f_**4 = [_−_0_._769_,_0_._599_,_0_._2232]_⊤_|_θ_3 = 25_◦_|
|_P_5||**_f_**5 = [0_._345_,_0_._475_,_0_._8095]_⊤_|_θ_3 = 20_◦_|



TABLE II 

GUIDANCE AND CONTROL PARAMETERS. 

|Method|||Parameter|
|---|---|---|---|
|PPTA function _µg_(_t_)|||_Tg_ = 150, _T ∗_<br>_g_ = 149|
|PPTA function _µc_(_t_)|||_Tc_ = 15, _T ∗_<br>_c_ = 14|
|PPT-BG in (20)|_ϵ_=|_π_<br>30 , _ϵ∗_=<br>_π_<br>12 , _ka_ = 0_._01, _kr_ = 0_._1||
|PPT-TC in (42)|_c_1 =_c_2 =_c_3 = 0_._2, _ρ_=_ϵ_, **_p_**(0) =**0**3|||
|APF in [15]|||_kp_ = 5, _kd_ = 2|
|PD in [6]|||_kp_ = 0_._05, _kd_ = 2|



**==> picture [250 x 97] intentionally omitted <==**

**==> picture [250 x 123] intentionally omitted <==**

**----- Start of picture text -----**<br>
(a) PPT-BG<br>(b) APF-BG<br>**----- End of picture text -----**<br>


Fig. 5. Comparison of the responses of PPT-BG and APF-BG under four distinct initial orientations labeled as ‘Ini 1’ to ‘Ini 4’. 

moreover, the convergence time increases with the initial error. This result highlights the crucial role of the PPTA function _µg_ ( _t_ ) in enabling practical prescribed-time convergence of _xs_ . Note that a faster convergence rate is accompanied by a larger velocity norm, as evident in the left subfigures of Fig. 5. 

**==> picture [229 x 107] intentionally omitted <==**

**==> picture [251 x 186] intentionally omitted <==**

**==> picture [172 x 8] intentionally omitted <==**

**----- Start of picture text -----**<br>
(a) Viewpoint 1 (b) Viewpoint 2<br>**----- End of picture text -----**<br>


Fig. 4. Boresight trajectories on S[2] in the inertial frame, where the purple squares denote different initial orientations and the red star is the desired orientation _**x**[∗]_ . 

Fig. 6. Control responses of the proposed PPT-TC. 

## V. EXPERIMENTAL RESULTS 

We next verify the proposed reduced-attitude tracking controller (42), referred to as ‘PPT-TC’. The controller parameters are detailed in Table II. As a case study, the guided trajectory starting from the 4th initial orientation is selected as the reference trajectory. The closed-loop responses are shown in Fig. 6. As can be seen, the proposed PPT-TC ensures that the output-tracking errors _σe_ and _**ω** e_ , as well as the disturbance estimation error _**d**_[˜] , converge to small residual sets within the prescribed time _Tc[∗]_[=][14 s][;][moreover,][it][maintains] _[σ][e]_[within] the preset “tube” with a radius of _ρ_ = _ϵ_ . Consequently, the boresight vector _**x**_ reaches a small neighborhood around the desired orientation _**x**[∗]_ within the prescribed time _Tg[∗]_[= 149 s][,] while avoiding all forbidden zones, as shown in Fig. 7. This ensures successful completion of the boresight reorientation task within a required time of 150 s. 

In this section, the hardware-in-the-loop (HIL) experiments are performed to demonstrate the practical effectiveness of the proposed IBGC scheme. The experimental setup is provided in Fig. 8. The testbed consists of the following main modules: 1) a high-performance simulation computer (HPRTSC), which runs the attitude dynamics on the VxWorks system; 2) a threeaxis turntable for simulating the spacecraft attitude motion from the dynamics in HPRTSC; 3) a set of sensors including three grating encoders and four fiber-optic gyroscopes, which are mounted on the turntable and utilized for measuring Euler angles and angular velocities; 4) an actuator system consisting of four reaction wheels (RWs) and a control module that receives the torque signals from the controller in the HPRTSC and allocates corresponding torque commands to RWs. Each RW provides a maximum torque of 0 _._ 1 Nm and a maximum 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

9 

**==> picture [185 x 171] intentionally omitted <==**

Fig. 7. Boresight tracking trajectory on S[2] . 

speed of 5000 rpm. 

**==> picture [227 x 162] intentionally omitted <==**

**----- Start of picture text -----**<br>
Sensors<br>Measured Euler angle Actual Euler angle<br>& angular velocity<br>Measured angular velocity<br>Encoders Gyroscopes<br>Real-Time Simulation Computer Attitude Motion Simulator<br>Eul2Quat<br>Euler angle<br>Quat2Eul<br>Quaternion<br>Attitude System<br>Controller Dynamics<br>Simulated torque Measured torque<br>Actuator System<br>Torque<br> command<br>RW control module Reaction wheels Three-axis turntable<br>Quaternion<br>**----- End of picture text -----**<br>


Fig. 8. Schematic of the HIL testbed. 

To avoid the singularity that occurs when the pitch angle equals 90 _[◦]_ (caused by the structure limitations of turntable), the initial value of the boresight vector is selected as _**x**_ (0) = [0 _._ 809 _,_ 0 _._ 587 _,_ 0 _._ 0308] _[⊤]_ (i.e., Ini 2 in Fig. 4). In addition, the nominal inertia matrix and the disturbance _**d**_ are given in Sec. IV. The inertia uncertainties caused by phenomena, such as payload motion and appendage deployment, are set to ∆ _**J**_ = diag[ _−_ 3 tanh(0 _._ 1 _t_ ) _−_ 1 _,_ 2 sin(0 _._ 05 _t_ )+3 _,_ cos(0 _._ 1 _t_ )+3] kg _·_ m[2] , which injects time-varying inertia uncertainties into the closedloop systems. 

Two classical reduced-attitude control methods are compared with the proposed IBGC method. The first is the APFbased controller introduced in [15] (referred to as ‘APF’), which is defined as _**u**_ = _−kp_ _**R**[⊤]_ [ _**x**_ ] _×∇U_ ( _**x**_ ) _− kd_ _**ω**_ . The second is the PD control introduced in [6] (referred to as ‘PD’), expressed as _**u**_ = _kp_ _**R**[⊤]_ [ _**x**_ ] _×_ _**x** d − kd_ _**ω**_ , where _kp, kd >_ 0 are constant gains with values given in Table II. 

The experimental results of the proposed IBGC scheme are shown in Fig. 9. It is clear that the boresight error, defined as _xe_ := 1 _−_ _**x**[⊤]_ _**x**[∗]_ , converges to a very small neighborhood of the origin within the prescribed time _Tg[∗]_[= 149 s][. This implies] that the boresight vector _**x**_ achieves the desired orientation 

within the required time of 150 s. Furthermore, the torque outputs of the RWs remain within the magnitude limits. The comparison results are plotted in Fig. 10. As can be seen, both the APF and PD methods fail to achieve boresight reorientation within the required time of 150 s. While it is possible to improve their convergence time by increasing the control gains, this requires empirical parameter tuning. In contrast, the proposed IBGC scheme allows for explicit pre-specification of convergence time without dependence on gain selection, making it more suitable for practical applications. Furthermore, from the left subfigure of Fig. 10, one can observe that our scheme exhibits highest accuracy among these three methods. As dictated by Remark 2, the proposed IBGC scheme has strong robustness against both external disturbances and inertia uncertainties. This robustness stems from the incorporation of a PTDO (defined by (28) and (29)), which enables the proposed IBGC scheme to achieve high-precision boresight control in the perturbed and uncertain scenarios. While both the simulated APF and PD controllers are inertia-independent, their performance remains limited in the perturbed scenarios, due to the lack of disturbance compensation mechanisms. The 3D boresight trajectories for these three methods are presented in Fig. 11, from which it is clear that both IBGC and APF successfully avoid the forbidden pointing zones, whereas the PD controller fails. In summary, the experimental results demonstrate the practical effectiveness of the proposed IBGC scheme in terms of prescribed time and pointing avoidance. A video demonstrating the experimental results is available via the link https://youtu.be/mhHY0x6dFAE. 

**==> picture [251 x 116] intentionally omitted <==**

Fig. 9. Experimental responses of the proposed IBGC scheme. 

**==> picture [251 x 105] intentionally omitted <==**

Fig. 10. Comparison of experimental results. 

VI. CONCLUSIONS AND FUTURE WORKS 

This article develops a PPTA function and integrates it into the IBGC scheme, providing a systematic and flexible control 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

10 

**==> picture [185 x 180] intentionally omitted <==**

Case 1: _V_ ( _**y**_ ( _T[∗]_ )) _> v_ 2. It follows from (49) that _V_ ( _**y**_ ( _t_ )) decreases exponentially to the set _V_ ( _**y**_ ) _≤ v_ 2. This, together with the fact that _V_ ( _**y**_ ( _T[∗]_ )) _≤ v_ 1, ensures that _**y**_ ( _t_ ) remains within the set _V_ ( _**y**_ ) _≤ v_ 1 for all _t ≥ T[∗]_ . 

Case 2: _V_ ( _**y**_ ( _T[∗]_ )) _≤ v_ 2. Inspecting (48) finds that _V_[˙] ( _**y**_ ) = 0 on the level set _V_ ( _**y**_ ) = _v_ 2. This implies that the set _V_ ( _**y**_ ) _≤ v_ 2 is forward invariant. Thus, from the fact that _V_ ( _**y**_ ( _T[∗]_ )) _≤ v_ 2, it follows that _V_ ( _**y**_ ( _t_ )) _≤ v_ 2 for all _t ≥ T[∗]_ . 

With the above two cases in mind, one can easily conclude that _**y**_ ( _t_ ) remains within the set Ω given by (8) for all _t ≥ T[∗]_ . Furthermore, given that _T − T[∗] ≪ αT −_ 1, it is evident from (9) that the size of the set Ω can be artificially reduced by increasing _T[∗]_ closer to _T_ . According to Definition 1, one can conclude that the origin of (1) is PPTS. If U = R _[n]_ , it is easy to show the globally practical prescribed-time stability using radially unbounded Lyapunov functions. ■ 

Fig. 11. Comparison of 3D boresight trajectories. 

**==> picture [55 x 8] intentionally omitted <==**

framework to address the boresight orientation problem on S[2] under temporal and pointing constraints. The salient features of the proposed method, as demonstrated through simulation and experimental results, are two-fold: 1) it achieves boresight reorientation within a finite time that can be arbitrarily preassigned according to the required task completion time, while ensuring that the boresight vector avoids all forbidden pointing zones; 2) it enables precise reconstruction of unknown disturbances within a prescribed time. For future work, we envisage extending our method to multi-spacecraft attitude coordination with explicit consideration of tempo-spatial constraints. 

## APPENDIX A 

The proof is analyzed over two time intervals: [0 _, T[∗]_ ) and [ _T[∗] , ∞_ ). Consider the first time interval, in which _µ_ ( _t_ ) = _µp_ ( _t_ ). Multiplying both sides of (7) by the integrating factor ( _T − t_ ) _[−][αT]_ yields 

**==> picture [228 x 22] intentionally omitted <==**

whose left-hand side can be expressed as 

**==> picture [198 x 22] intentionally omitted <==**

Integrating both sides of (46) from 0 to _Te_ yields 

**==> picture [244 x 37] intentionally omitted <==**

Therefore, the solution of the system (1) converges to the set _V_ ( _**y**_ ) _≤ v_ 1 at the prescribed time _t_ = _T[∗]_ . 

We next consider the time interval [ _T[∗] , ∞_ ), where _µ_ ( _t_ ) _≥ µ_ ( _T[∗]_ ) _>_ 0. From (7), it follows that 

**==> picture [160 x 12] intentionally omitted <==**

with _αs_ := _αµ_ ( _T[∗]_ ). Then, one can easily deduce that 

**==> picture [237 x 25] intentionally omitted <==**

To proceed, two cases are discussed. 

Taking the time derivative of _U_ ( _**x** r_ ) along (18) yields 

**==> picture [171 x 28] intentionally omitted <==**

which implies that _U_ ( _**x** r_ ) is bounded. Thus, we have _**x** r_ ( _t_ ) _∈ Fϵ_ for all _t ≥_ 0 and _**x** r_ (0) _∈Fϵ_ , that is, the practical free space _Fϵ_ is forward invariant. Applying LaSalle’s invariance principle, we further conclude that the solution of (18) asymptotically converges to the set of critical points, given by 

**==> picture [179 x 13] intentionally omitted <==**

It is easy to verify that [ _**x** r_ ] _[⊤] ×[∇][U]_[(] _**[x]**[r]_[)][=] **[0]**[holds][if][and][only] if _**x** r_ and _∇U_ ( _**x** r_ ) are collinear, or _∇U_ ( _**x** r_ ) = **0** . Given that _**x**[∗] ∈_ S[2] _\_[�] _[m] i_ =0 _[I][i]_[and] _[∇][ϕ][i]_[(] _**[x]**[⊤] r_ _**[f]**[i]_[)] _[ ≥]_[0][,][it][follows][from][(16)] that _∇U_ ( _**x** r_ ) = **0** , thus precluding the latter condition. Next, we consider two cases to analyze the former one. 

_Case 1:_ _**x** r ∈_ S[2] _\_[�] _[m] i_ =0 _[I][i]_[,][indicating][that] _**[x]**[r]_[remains][out-] side the influence regions of all forbidden pointing constraints. In this case, we have _∇ϕi_ ( _**x**[⊤] r_ _**[f]**[i]_[) = 0][for][all] _[i][ ∈]_[I][.][Then,][the] gradient _∇U_ ( _**x** r_ ) given by (16) reduces to _∇U_ ( _**x** r_ ) = _−ka_ _**x**[∗]_ . Solving [ _**x** r_ ] _[⊤] ×[∇][U]_[(] _**[x]**[r]_[)][=] _[k][a]_[[] _**[x]**[r]_[]] _[×]_ _**[x]**[∗]_[=] **[0]**[yields] _**[x]**[r]_[=] _[±]_ _**[x]**[∗]_[.] However, since _−_ _**x**[∗] ∈P_ 0 by construction, the only feasible solution is the desired equilibrium _**x** r_ = _**x**[∗]_ . _Case 2:_ _**x** r ∈Ii_ , _i ∈_ I. As the influence regions of pointing constraints are pairwise disjoint, it is sufficient to examine the critical points for each pointing constraint _Pi_ separately. Then, [ _**x** r_ ] _[⊤] ×[∇][U]_[(] _**[x]**[r]_[) =] **[ 0]**[ is equivalent to (19). As] _**[ x]**[∗][∈]_[S][2] _[\]_[�] _[m] i_ =0 _[I][i]_ and _−_ _**x**[∗] ∈P_ 0, it is evident that [ _**x** r_ ] _×_ _**x**[∗]_ = **0** for _**x** r ∈Ii_ , _i ∈_ I. According to the property of _∇ϕi_ ( _·_ ), we have that _∇ϕi_ ( _**x**[⊤] r_ _**[f]**[i]_[)] _[ ≥]_[0][, with equality holding only when] _**[ x]**[⊤] r_ _**[f]**[i]_[=] _[ ε][∗] i_[.] Given this, (19) requires that _**x**[⊤] r_ _**[f]**[i][< ε][∗] i_[,][and][that][the][vectors] [ _**x** r_ ] _×_ _**x**[∗]_ and [ _**x** r_ ] _×_ _**f** i_ have the same direction. As shown in Fig. 12(a), [ _**x** r_ ] _×_ _**x**[∗]_ points in the opposite direction to the vector [ _**x** r_ ] _×_ _**f**_ 0 for all _**x** r ∈_ int( _I_ 0), indicating that no critical points exist in the set _**x** r ∈I_ 0. We next consider the case _**x** r ∈ Ii_ , _i ∈_ I _\ {_ 0 _}_ , where the critical points (if they exist) lie on the plane spanned by _**x**[∗]_ and _**f** i_ , specifically on the side of _**f** i_ opposite to _**x**[∗]_ , as shown in Fig. 12(b). This condition ensures that [ _**x** r_ ] _×_ _**x**[∗]_ and [ _**x** r_ ] _×_ _**f** i_ point in the same direction. We thus 

JOURNAL OF L[A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 

11 

only need to determine whether the magnitude of both sides of (19) are equal. Since dS2( _**x** r,_ _**x**[∗]_ ) _< π_ and dS2( _**x** r,_ _**f** i_ ) _< π_ , (19) implies that 

**==> picture [204 x 25] intentionally omitted <==**

We note that the left-hand side of (50) varies within a bounded interval (0 _, di_ ] with some _di >_ 0, whereas the right-hand side monotonically increases from 0 to _∞_ , as _**x**[⊤] r_ _**[f]**[i]_[increases from] _ε[∗] i_[to] _[ε][i]_[.][This][implies][that,][for][each][forbidden][zone] _[P][i]_[,] _[i][∈]_ I _\ {_ 0 _}_ , there certainly exists a single critical point _**x** r_ = _**c** i_ that satisfies (50) (equivalent to (19)). ■ 

**==> picture [98 x 100] intentionally omitted <==**

**==> picture [91 x 99] intentionally omitted <==**

**==> picture [193 x 8] intentionally omitted <==**

**----- Start of picture text -----**<br>
(a) Forbidden zone P 0 (b) Forbidden zone Pi , i ̸ = 0<br>**----- End of picture text -----**<br>


Fig. 12. Illustration of potential critical points for _i_ -th forbidden zone. 

## REFERENCES 

- [1] S. Gao, X. Liu, Y. Jing, and G. M. Dimirovski, “Finite-time prescribed performance control for spacecraft attitude tracking,” _IEEE/ASME Transactions On Mechatronics_ , vol. 27, no. 5, pp. 3087–3098, 2022. 

- [2] H. Yang, Q. Hu, H. Dong, X. Zhao, and D. Li, “Optimized datadriven prescribed performance attitude control for actuator saturated spacecraft,” _IEEE/ASME Transactions on Mechatronics_ , vol. 28, no. 3, pp. 1616–1626, 2023. 

- [3] X. Shao, Q. Hu, Y. Shi, and Y. Zhang, “Fault-tolerant control for full-state error constrained attitude tracking of uncertain spacecraft,” _Automatica_ , vol. 151, p. 110907, 2023. 

- [4] Q. Meng, H. Yang, and B. Jiang, “Second-order sliding-mode on SO(3) and fault-tolerant spacecraft attitude control,” _Automatica_ , vol. 149, p. 110814, 2023. 

- [5] F. Bullo, R. M. Murray, and A. Sarti, “Control on the sphere and reduced attitude stabilization,” _IFAC Proceedings Volumes_ , vol. 28, no. 14, pp. 495–501, 1995. 

- [6] N. A. Chaturvedi, A. K. Sanyal, and N. H. McClamroch, “Rigid-body attitude control,” _IEEE Control Systems Magazine_ , vol. 31, no. 3, pp. 30–51, 2011. 

- [7] C. M. Pong and D. W. Miller, “Reduced-attitude boresight guidance and control on spacecraft for pointing, tracking, and searching,” _Journal of Guidance, Control, and Dynamics_ , vol. 38, no. 6, pp. 1027–1035, 2015. 

   - [13] F. Celani and D. Lucarelli, “Spacecraft attitude motion planning using gradient-based optimization,” _Journal of Guidance, Control, and Dynamics_ , vol. 43, no. 1, pp. 140–145, 2020. 

   - [14] R. Calaon and H. Schaub, “Constrained attitude maneuvering via modified-rodrigues-parameter-based motion planning algorithms,” _Journal of Spacecraft and Rockets_ , vol. 59, no. 4, pp. 1342–1356, 2022. 

   - [15] Q. Hu, B. Chi, and M. R. Akella, “Reduced attitude control for boresight alignment with dynamic pointing constraints,” _IEEE/ASME Transactions on Mechatronics_ , vol. 24, no. 6, pp. 2942–2952, 2019. 

   - [16] X. Shao, Q. Hu, Z. H. Zhu, and Y. Zhang, “Fault-tolerant reducedattitude control for spacecraft constrained boresight reorientation,” _Journal of Guidance, Control, and Dynamics_ , vol. 45, no. 8, pp. 1481–1495, 2022. 

   - [17] Y. Liu, Q. Hu, and G. Feng, “Adaptive reduced attitude control for rigid spacecraft with elliptical pointing constraints,” _IEEE Transactions on Aerospace and Electronic Systems_ , vol. 59, no. 4, pp. 3835–3847, 2023. 

   - [18] Y. Liu, H. Li, R. Lu, Z. Zuo, and X. Li, “An overview of finite/fixed-time control and its application in engineering systems,” _IEEE/CAA Journal of Automatica Sinica_ , vol. 9, no. 12, pp. 2106–2120, 2022. 

   - [19] Z. Zuo, J. Song, B. Tian, and M. Basin, “Robust fixed-time stabilization control of generic linear systems with mismatched disturbances,” _IEEE Transactions on Systems, Man, and Cybernetics: Systems_ , vol. 52, no. 2, pp. 759–768, 2022. 

   - [20] B. Xiao, X. Wu, L. Cao, and X. Hu, “Prescribed time attitude tracking control of spacecraft with arbitrary disturbance,” _IEEE Transactions on Aerospace and Electronic Systems_ , vol. 58, no. 3, pp. 2531–2540, 2021. 

   - [21] B. Li, T. Guan, X. Guan, K. Zhang, and K.-F. C. Yiu, “Optimal fixedtime sliding mode control for spacecraft constrained reorientation,” _IEEE Transactions on Automatic Control_ , vol. 69, no. 4, pp. 2676–2683, 2024. 

   - [22] A. J. Munoz-Vazquez, J. D. S´anchez-Torres, E. Jimenez-Rodriguez, and A. G. Loukianov, “Predefined-time robust stabilization of robotic manipulators,” _IEEE/ASME Transactions on Mechatronics_ , vol. 24, no. 3, pp. 1033–1040, 2019. 

   - [23] T. Yucelen, Z. Kan, and E. Pasiliao, “Finite-time cooperative engagement,” _IEEE Transactions on Automatic Control_ , vol. 64, no. 8, pp. 3521–3526, 2018. 

   - [24] C. Hua, P. Ning, and K. Li, “Adaptive prescribed-time control for a class of uncertain nonlinear systems,” _IEEE Transactions on Automatic Control_ , vol. 67, no. 11, pp. 6159–6166, 2021. 

   - [25] X. Chen, Y. Wang, Y. Wang, and Y. Song, “Time axis shifting finitegain-based prescribed-time tracking control under nonvanishing disturbances,” _IEEE Transactions on Industrial Electronics_ , vol. 71, no. 12, pp. 16 368–16 376, 2024. 

   - [26] W. Cheng, K. Zhang, and B. Jiang, “Fixed-time and prescribed-time fault-tolerant optimal tracking control for heterogeneous multiagent systems,” _IEEE Transactions on Automation Science and Engineering_ , vol. 21, no. 4, pp. 7275–7286, 2024. 

   - [27] P. Ning, S. N. Dashkovskiy, C. Hua, and K. Li, “Dual-gain function based prescribed-time output feedback control nonlinear time-delay systems,” _SIAM Journal on Control and Optimization_ , vol. 62, no. 4, pp. 2254–2272, 2024. 

   - [28] A.-M. Zou, Y. Liu, Z.-G. Hou, and Z. Hu, “Practical predefined-time output-feedback consensus tracking control for multiagent systems,” _IEEE Transactions on Cybernetics_ , vol. 53, no. 8, pp. 5311–5322, 2022. 

   - [29] D. Swaroop, J. K. Hedrick, P. P. Yip, and J. C. Gerdes, “Dynamic surface control for a class of nonlinear systems,” _IEEE Transactions on Automatic Control_ , vol. 45, no. 10, pp. 1893–1899, 2000. 

   - [30] A. Shakouri and N. Assadian, “Prescribed-time control for perturbed euler-lagrange systems with obstacle avoidance,” _IEEE Transactions on Automatic Control_ , vol. 67, no. 7, pp. 3754–3761, 2021. 

- [8] K. Spindler, “Attitude maneuvers which avoid a forbidden direction,” _Journal of Dynamical and Control Systems_ , vol. 8, no. 1, pp. 1–22, 2002. 

- [9] Q. Shen, C. Yue, C. H. Goh, B. Wu, and D. Wang, “Rigid-body attitude stabilization with attitude and angular rate constraints,” _Automatica_ , vol. 90, pp. 157–163, 2018. 

- [10] J. Yang, Y. Duan, M. K. Ben-Larbi, and E. Stoll, “Potential fieldbased sliding surface design and its application in spacecraft constrained reorientation,” _Journal of Guidance, Control, and Dynamics_ , vol. 44, no. 2, pp. 399–409, 2021. 

- [11] Z. Kang, Q. Shen, S. Wu, and C. J. Damaren, “Saturated attitude control of multispacecraft systems on so (3) subject to mixed attitude constraints with arbitrary initial attitude,” _IEEE Transactions on Aerospace and Electronic Systems_ , vol. 59, no. 5, pp. 5158–5173, 2023. 

- [12] X. Tan, S. Berkane, and D. V. Dimarogonas, “Constrained attitude maneuvers on SO(3): Rotation space sampling, planning and low-level control,” _Automatica_ , vol. 112, p. 108659, 2020. 

