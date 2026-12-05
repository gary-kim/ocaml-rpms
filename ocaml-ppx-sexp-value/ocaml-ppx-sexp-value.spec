Name:           ocaml-ppx-sexp-value
Version:        0.17.0
Release:        1%{?dist}
Summary:        A ppx rewriter that simplifies building s-expressions from ocaml values

License:        MIT
URL:            https://github.com/janestreet/ppx_sexp_value
Source0:        %{url}/archive/v%{version}/ppx_sexp_value-%{version}.tar.gz

ExcludeArch:    %{ix86}

BuildSystem:    dune
BuildRequires:  ocaml >= 5.1.0
BuildRequires:  ocaml-dune >= 3.11.0
BuildRequires:  ocaml-base-devel >= 0.17
BuildRequires:  ocaml-ppx-here-devel >= 0.17
BuildRequires:  ocaml-ppx-sexp-conv-devel >= 0.17
BuildRequires:  ocaml-ppxlib-devel >= 0.28.0

%description
A ppx rewriter that simplifies building s-expressions from ocaml values

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{_isa} = %{version}-%{release}
Requires:       ocaml-base-devel%{?_isa}
Requires:       ocaml-ppx-here-devel%{?_isa}
Requires:       ocaml-ppx-sexp-conv-devel%{?_isa}
Requires:       ocaml-ppxlib-devel%{?_isa}

%description    devel
The %{name}-devel package contains libraries and signature files for
developing applications that use %{name}.

%prep
%autosetup -n ppx_sexp_value-%{version}

%files -f .ofiles
%license LICENSE.md
%doc CHANGES.md README.md

%files devel -f .ofiles-devel

%changelog
%autochangelog
