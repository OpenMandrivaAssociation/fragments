%undefine _debugsource_packages

Name:           fragments
Version:        3.0.1
Release:        2
Summary:        A GTK4 BitTorrent Client
License:        GPL-3.0
Group:          Productivity/Networking/Other
URL:            https://gitlab.gnome.org/World/Fragments
Source0:        https://gitlab.gnome.org/World/Fragments/-/archive/%{version}/Fragments-%{version}.tar.bz2
Source1:        vendor.tar.xz
Source2:        cargo_config
Patch0:         fragments-openssl-sys-4.patch
Patch1:         fragments-curl-openssl4.patch
Patch2:         fragments-ashpd-never.patch

BuildRequires:  gettext
BuildRequires:  appstream-util
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  git
BuildRequires:  libxml2-utils
BuildRequires:  meson
BuildRequires:  pkgconfig(openssl)
BuildRequires:  rust-packaging
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gio-2.0) >= 2.66
BuildRequires:  pkgconfig(glib-2.0) >= 2.66
BuildRequires:  pkgconfig(gtk4) >= 4.0.0
BuildRequires:  pkgconfig(libadwaita-1) >= 1.0.0
BuildRequires:  pkgconfig(sqlite3) >= 3.20
Requires:       transmission-daemon

%description
Fragments is an easy to use BitTorrent client which follows the
GNOME HIG and includes well thought-out features.

%lang_package

%prep
# Unpack the vendor tree from Source1, then apply the openssl patch by hand.
%autosetup -a1 -N -n Fragments-%{version}
%patch 0 -p1
%patch 1 -p1
%patch 2 -p1
mkdir .cargo
cp %{SOURCE2} .cargo/config
# cargo --frozen rejects an edited vendored file until its checksum matches.
sum=$(sha256sum vendor/openssl-sys/build/main.rs | awk '{print $1}')
sed -i -e "s|\(\"build/main.rs\":\) *\"[0-9a-f]\{64\}|\1\"${sum}|" \
	vendor/openssl-sys/.cargo-checksum.json
sum=$(sha256sum vendor/curl-sys/curl/lib/vtls/openssl.c | awk '{print $1}')
sed -i -e "s|\(\"curl/lib/vtls/openssl.c\":\) *\"[0-9a-f]\{64\}|\1\"${sum}|" \
	vendor/curl-sys/.cargo-checksum.json
sum=$(sha256sum vendor/ashpd/src/desktop/clipboard.rs | awk '{print $1}')
sed -i -e "s|\(\"src/desktop/clipboard.rs\":\) *\"[0-9a-f]\{64\}|\1\"${sum}|" \
	vendor/ashpd/.cargo-checksum.json

%build
%meson
%meson_build

%install
%meson_install
%find_lang fragments %{?no_lang_C}

%files -f fragments.lang
%license COPYING.md
%doc README.md
%{_bindir}/fragments
%{_datadir}/applications/de.haeckerfelix.Fragments.desktop
%{_datadir}/glib-2.0/schemas/de.haeckerfelix.Fragments.gschema.xml
%{_datadir}/icons/hicolor/
%{_datadir}/metainfo/de.haeckerfelix.Fragments.metainfo.xml
%{_datadir}/dbus-1/services/de.haeckerfelix.Fragments.service
%{_datadir}/fragments/
