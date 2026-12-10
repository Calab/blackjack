# Wraps the prebuilt PyInstaller binary; nothing is compiled here.
# Built by build-rpm.sh, which passes pkg_version. Only the name, summary, URL
# and description differ between CSD apps; keep the rest identical.

# The binary is a PyInstaller bundle: stripping it or splitting out debuginfo
# can corrupt it, so leave it exactly as built. Build-id links are off because
# every PyInstaller binary shares the same bootloader, so two CSD apps would
# otherwise try to own the same /usr/lib/.build-id/ file.
%global debug_package %{nil}
%global __os_install_post %{nil}
%global _build_id_links none

Name:           csd-blackjack
%global appid %(echo %{name} | sed 's/^csd-//')
Version:        %{pkg_version}
Release:        1%{?dist}
Summary:        Blackjack card game
License:        GPL-3.0-or-later
URL:            https://github.com/Calab/blackjack
BuildArch:      x86_64

Source0:        %{name}
Source1:        ca.csd.%{appid}.desktop
Source2:        ca.csd.%{appid}.metainfo.xml
Source3:        ca.csd.%{appid}.png
Source4:        LICENSE

# Required by soname rather than package name, so it resolves on Fedora, RHEL
# and openSUSE alike (the libraries are loaded at run time, so rpm does not
# detect them on its own).
Requires:       libopenal.so.1()(64bit)
Requires:       libpulse.so.0()(64bit)

# The binary bundles its own Python and libraries: no dependencies are scanned from it.
AutoReqProv:    no

%description
CSD Blackjack is a blackjack card game for the desktop, with splitting,
doubling down, insurance and several card designs.

%prep

%build

%install
install -D -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/%{name}
install -D -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/ca.csd.%{appid}.desktop
install -D -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/metainfo/ca.csd.%{appid}.metainfo.xml
install -D -m 0644 %{SOURCE3} %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ca.csd.%{appid}.png
install -D -m 0644 %{SOURCE4} %{buildroot}%{_datadir}/licenses/%{name}/LICENSE

%files
%license %{_datadir}/licenses/%{name}/LICENSE
%{_bindir}/%{name}
%{_datadir}/applications/ca.csd.%{appid}.desktop
%{_datadir}/metainfo/ca.csd.%{appid}.metainfo.xml
%{_datadir}/icons/hicolor/256x256/apps/ca.csd.%{appid}.png
