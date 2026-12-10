# The binary is a PyInstaller bundle: stripping it or splitting out debuginfo
# can corrupt it, so leave it exactly as built.
%global debug_package %{nil}
%global __strip /bin/true

Name:           csd-blackjack
Version:        %{pkg_version}
Release:        1%{?dist}
Summary:        Blackjack card game
License:        GPL-3.0-or-later

Source0:        csd-blackjack
Source1:        ca.csd.blackjack.desktop
Source2:        ca.csd.blackjack.metainfo.xml
Source3:        ca.csd.blackjack.png
Source4:        LICENSE

# Required by soname rather than package name, so it resolves on Fedora, RHEL
# and openSUSE alike (the libraries are loaded at run time, so rpm does not
# detect them on its own).
Requires:       libopenal.so.1()(64bit)
Requires:       libpulse.so.0()(64bit)

%description
CSD Blackjack is a blackjack card game for the desktop, with splitting,
doubling down, insurance and several card designs.

%prep

%build

%install
install -D -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/csd-blackjack
install -D -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/ca.csd.blackjack.desktop
install -D -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/metainfo/ca.csd.blackjack.metainfo.xml
install -D -m 0644 %{SOURCE3} %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ca.csd.blackjack.png
install -D -m 0644 %{SOURCE4} %{buildroot}%{_datadir}/licenses/%{name}/LICENSE

%files
%license %{_datadir}/licenses/%{name}/LICENSE
%{_bindir}/csd-blackjack
%{_datadir}/applications/ca.csd.blackjack.desktop
%{_datadir}/metainfo/ca.csd.blackjack.metainfo.xml
%{_datadir}/icons/hicolor/256x256/apps/ca.csd.blackjack.png
