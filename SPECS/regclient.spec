%define debug_package %{nil}

%global gh_user regclient

Name:           regclient
Version:        0.12.1
Release:        1%{?dist}
Summary:        Docker and OCI Registry Client in Go and tooling using those libraries
Group:          Applications/System
License:        Apache-2.0
URL:            https://github.com/%{gh_user}/%{name}
Source:         https://github.com/%{gh_user}/%{name}/archive/v%{version}.tar.gz
BuildRequires:  git golang

%description
Client interface for the registry API. This includes regctl for a
command line interface to manage registries.

%prep
%setup -q -n %{name}-%{version}

%build
export GOTOOLCHAIN=go1.26.0+auto
make fmt goimports vet test binaries
# go build -o %{_builddir}/bin/%{name}

%install
install -Dm0755 %{_builddir}/%{name}-%{version}/bin/regbot %{buildroot}%{_bindir}/regbot
install -Dm0755 %{_builddir}/%{name}-%{version}/bin/regctl %{buildroot}%{_bindir}/regctl
install -Dm0755 %{_builddir}/%{name}-%{version}/bin/regsync %{buildroot}%{_bindir}/regsync

%files
%{_bindir}/regbot
%{_bindir}/regctl
%{_bindir}/regsync

%changelog
* Sun Dec 27 2026 Jamie Curnow <jc@jc21.com> 0.12.1-1
- https://github.com/regclient/regclient/releases/tag/v0.12.1

* Mon Dec 7 2026 Jamie Curnow <jc@jc21.com> 0.12.0-1
- https://github.com/regclient/regclient/releases/tag/v0.12.0

* Tue Nov 3 2026 Jamie Curnow <jc@jc21.com> 0.11.7-1
- https://github.com/regclient/regclient/releases/tag/v0.11.7

* Thu Sep 3 2026 Jamie Curnow <jc@jc21.com> 0.11.6-1
- https://github.com/regclient/regclient/releases/tag/v0.11.6

* Wed May 27 2026 Jamie Curnow <jc@jc21.com> 0.11.5-1
- https://github.com/regclient/regclient/releases/tag/v0.11.5

* Tue May 12 2026 Jamie Curnow <jc@jc21.com> 0.11.4-1
- https://github.com/regclient/regclient/releases/tag/v0.11.4

* Wed Apr 15 2026 Jamie Curnow <jc@jc21.com> 0.11.3-1
- https://github.com/regclient/regclient/releases/tag/v0.11.3

* Tue Feb 24 2026 Jamie Curnow <jc@jc21.com> 0.11.2-1
- https://github.com/regclient/regclient/releases/tag/v0.11.2

* Mon Dec 8 2025 Jamie Curnow <jc@jc21.com> 0.11.1-1
- https://github.com/regclient/regclient/releases/tag/v0.11.1

* Tue Dec 2 2025 Jamie Curnow <jc@jc21.com> 0.11.0-1
- https://github.com/regclient/regclient/releases/tag/v0.11.0

* Mon Nov 10 2025 Jamie Curnow <jc@jc21.com> 0.10.0-1
- https://github.com/regclient/regclient/releases/tag/v0.10.0

* Mon Sep 1 2025 Jamie Curnow <jc@jc21.com> 0.9.2-1
- https://github.com/regclient/regclient/releases/tag/v0.9.2

* Mon Aug 25 2025 Jamie Curnow <jc@jc21.com> 0.9.1-1
- https://github.com/regclient/regclient/releases/tag/v0.9.1

* Tue Jul 1 2025 Jamie Curnow <jc@jc21.com> 0.9.0-1
- https://github.com/regclient/regclient/releases/tag/v0.9.0

* Thu Apr 24 2025 Jamie Curnow <jc@jc21.com> 0.8.3-1
- https://github.com/regclient/regclient/releases/tag/v0.8.3

* Tue Apr 22 2025 Jamie Curnow <jc@jc21.com> 0.8.2-1
- https://github.com/regclient/regclient/releases/tag/v0.8.2
