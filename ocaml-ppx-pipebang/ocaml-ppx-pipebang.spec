Name:           ocaml-ppx-pipebang
Version:        0.17.0
Release:        1%{?dist}
Summary:        A ppx rewriter that inlines the reverse application operator `|>`
License:        MIT
URL:            https://github.com/janestreet/ppx_pipebang
Source0:        %{url}/archive/v%{version}/ppx_pipebang-%{version}.tar.gz

ExcludeArch:    %{ix86}

BuildSystem:    dune
BuildRequires:  ocaml >= 5.1.0
BuildRequires:  ocaml-dune >= 3.11.0
BuildRequires:  ocaml-ppxlib-devel >= 0.28.0

%description
A ppx rewriter that inlines the reverse application operator `|>`

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{_isa} = %{version}-%{release}
Requires:       ocaml-ppxlib-devel%{?_isa}

%description    devel
The %{name}-devel package contains libraries and signature files for
developing applications that use %{name}.

%prep
%autosetup -n ppx_pipebang-%{version}

%files -f .ofiles
%license LICENSE.md
%doc CHANGES.md README.md

%files devel -f .ofiles-devel

%changelog
%autochangelog
