%global tl_name physics2
%global tl_revision 69369

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.1
Release:	%{tl_revision}.1
Summary:	Macros for typesetting maths faster and more simply
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/physics2
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/physics2.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/physics2.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/physics2.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The physics2 package defines commands for typesetting maths formulae
faster and more simply. physics2 is a modularized package, each module
provides its own function. You can load modules separately after loading
physics2. Modules of physics provide the following support: Automatic
braces; Dirac bra-ket notation; Easy way to typeset diagonal matrices
and matrices with similar entries; Double cross and double dot (binary)
operators for tensors.

