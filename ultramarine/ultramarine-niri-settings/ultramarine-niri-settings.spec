Name:		ultramarine-niri-settings
Version:	0.1.12
Release:	1%{?dist}
Summary:	Default configuration for Ultramarine Niri

License:	GPL-3.0-or-later
URL:		https://github.com/Ultramarine-Linux/%{name}
Source0:	%{url}/archive/refs/tags/v%{version}.tar.gz
BuildArch:	noarch

BuildRequires:	make
BuildRequires:	systemd-rpm-macros

Requires:	niri
Requires:	noctalia
Requires:	noctalia-greeter

%description
%{summary}.

%prep
%autosetup

%build

%install
%make_install

%files
%license LICENSE
%doc README.md
# niri configs
%dir %{_sysconfdir}/niri
%{_sysconfdir}/niri/config.kdl
%{_datadir}/ultramarine-niri/

# greeter
%config(noreplace) %{_sysconfdir}/greetd/ultramarine-niri.toml
%dir %{_unitdir}/greetd.service.d
%{_unitdir}/greetd.service.d/ultramarine-niri.conf

# user services
%dir %{_userunitdir}/niri.service.d
%{_userunitdir}/niri.service.d/ultramarine-niri.conf
%dir %{_userunitdir}/nirinit.service.d
%{_userunitdir}/nirinit.service.d/ultramarine-niri.conf

# default user configs
%{_sysconfdir}/skel/.config/niri/
%{_sysconfdir}/skel/.config/noctalia/
%{_sysconfdir}/skel/.config/nirinit/

# desktop integration
%config(noreplace) %{_sysconfdir}/xdg/niri-xdg-terminals.list
%{_appsdir}/niri-mimeapps.list
%{_appsdir}/ultramarine-noctalia-settings.desktop
%{_datadir}/glib-2.0/schemas/60-ultramarine-niri.gschema.override

%changelog
* Sat Nov 21 2026 Its-J <jonah@fyralabs.com> - 0.1.2-1
- Initial package
