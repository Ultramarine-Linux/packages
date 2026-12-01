%undefine _disable_source_fetch

Name: ultramarine-backgrounds
# This version tracks the upstream version tag. Do not bump this when branching a new release unless the upstream release matches.
Version: 45.3
Release: 1%{?dist}
BuildArch: noarch
# details for the artworks' licenses can be seen in the COPYING file
License: CC-BY-SA-4.0 AND CC0-1.0
Summary: Ultramarine backgrounds
Provides: desktop-backgrounds = %{version}-%{release}
Recommends: ultramarine-backgrounds-compat = %{version}-%{release}
BuildRequires: make ImageMagick
URL:            https://github.com/Ultramarine-Linux/backgrounds
Source0: %{url}/archive/refs/tags/%{version}.tar.gz

%description
This package contains desktop backgrounds for the Ultramarine default theme.

%package    common
Summary:    Ultramarine backgrounds: common files
Provides:   ultramarine-backgrounds-common = %{version}-%{release}
Provides:   ultramarine-backgrounds-basic = %{version}-%{release}

Obsoletes:   ultramarine-backgrounds-common < %{version}-%{release}
%description    common
The actual desktop background files for Ultramarine.

%package        gnome
Summary:        The default Fedora wallpaper from GNOME desktop
Requires:   ultramarine-backgrounds-common = %{version}-%{release}
# starting with this release, gnome uses picture-uri instead of picture-filename
# see gnome bz #633983
Requires:       gsettings-desktop-schemas >= 2.91.92
Provides:       system-backgrounds-gnome = %{version}-%{release}
License:        CC0

%description    gnome
The desktop-backgrounds-gnome package sets default background in GNOME-based desktops

%package        kde
Summary:        The default KDE wallpaper from KDE desktop
Requires:       ultramarine-backgrounds-common = %{version}-%{release}
Provides:       system-backgrounds-kde = %{version}-%{release}
License:        CC0

%description    kde
The desktop-backgrounds-kde package sets default background in the KDE Plasma desktop

%package        compat
Summary:        Compatibility package for ultramarine-backgrounds
Requires:   ultramarine-backgrounds-common = %{version}-%{release}
Provides: system-backgrounds-compat = %{version}-%{release}
Provides: desktop-backgrounds-compat  = %{version}-%{release}
License:        CC0

%description    compat
The desktop-backgrounds-compat package contains compatibility symlinks for other desktop environments.

%prep
%autosetup -n backgrounds-%{version}


%install
rm -rf $RPM_BUILD_ROOT
%make_install

mkdir -p %{buildroot}%{_datadir}/glib-2.0/schemas/


# Symlink the backgrounds for KDE


kde_all() {
    local light=$1
    local dark=$2
    local wallname=$3
    ln -rsf "%{buildroot}%{_datadir}/backgrounds/ultramarine-linux/$light" "%{buildroot}%{_datadir}/wallpapers/$wallname/contents/images/3840x2160.png"
    ln -rsf "%{buildroot}%{_datadir}/backgrounds/ultramarine-linux/$dark" "%{buildroot}%{_datadir}/wallpapers/$wallname/contents/images_dark/3840x2160.png"
}

kde_one() {
    local file=$1
    local wallname=$2
    ln -rsf "%{buildroot}%{_datadir}/backgrounds/ultramarine-linux/$file" "%{buildroot}%{_datadir}/wallpapers/$wallname/contents/images/3840x2160.png"
}


kde_all 38/tortuga-{light,dark}.png "Tortuga"
kde_all 39/foresty-skies-{l,d}.png "Forresty Skies"
kde_all 40/lost-{light,dark}.png "Lost"
kde_all 40/umbrella-{light,dark}.png "Umbrella"
kde_one 41~beta/um41-beta.png "Ultramarine 41 Beta"
kde_all 41/viewports-{light,dark}.png "Viewports"
kde_one 41/viewport-fake-dark.png "Viewports (Fake Dark)"
kde_all 41/paradise-{light,dark}.png "Paradise"
kde_one 42/sea-of-imagination-dark-alt-a.png "Sea of Imagination (Dark Alt A)"
kde_one 42/sea-of-imagination-dark-alt-b.png "Sea of Imagination (Dark Alt B)"
kde_all 42/sea-of-imagination{,-dark}.png "Sea of Imagination"
kde_all 43/"Valley Bowl "{Day,Night}time.png "Valley Bowl"
kde_all 44/Breakthrough-{Light,Dark}.png "Breakthrough"
kde_all 45/frutiger-{light,dark}.png "Frutiger"
kde_all 45/vitruvian_mizuki-{light,dark}.png "Vitruvian Mizuki"
kde_one preview/blueprint.png "Ultramarine Preview"
kde_all ultramarine/ultramarine-{light,dark}.png "Ultramarine"
kde_one extras/mizuki.png "Mizuki at Home"

# Compat files

compat_link() {
    local file=$1
    local dest=$2
    ln -rsf "%{buildroot}%{_datadir}/backgrounds/ultramarine-linux/$file" "%{buildroot}%{_datadir}/backgrounds/$dest"
}


DEFAULT_WALL="45/frutiger-light.png"
DEFAULT_DARK_WALL="45/frutiger-dark.png"
DEFAULT_XML="45/frutiger.xml"

# Let's generate our default gschema override file

cat << EOF > %{buildroot}%{_datadir}/glib-2.0/schemas/30_default_backgrounds.gschema.override
[org.gnome.desktop.background]
picture-uri='file://%{_datadir}/backgrounds/default.png'
picture-uri-dark='file:///%{_datadir}/backgrounds/default-dark.png'
EOF


compat_link "$DEFAULT_WALL" default.png
compat_link "$DEFAULT_DARK_WALL" default-dark.png
compat_link "$DEFAULT_XML" default.xml

mkdir -p %{buildroot}%{_datadir}/backgrounds/images/

compat_link "$DEFAULT_WALL" images/default.png
compat_link "$DEFAULT_WALL" images/default-5_4.png
compat_link "$DEFAULT_WALL" images/default-16_9.png
compat_link "$DEFAULT_WALL" images/default-16_10.png

compat_link "$DEFAULT_DARK_WALL" images/default-dark.png
compat_link "$DEFAULT_DARK_WALL" images/default-dark-5_4.png
compat_link "$DEFAULT_DARK_WALL" images/default-dark-16_9.png
compat_link "$DEFAULT_DARK_WALL" images/default-dark-16_10.png

# HACK(42): Remove in 43 once we make JXL the new default format for wallpapers
# We need JXL for the default wallpaper, for now, for XFCE
# see: https://src.fedoraproject.org/rpms/desktop-backgrounds/blob/rawhide/f/desktop-backgrounds.spec#_214
(cd %{buildroot}%{_datadir}/backgrounds/images;
    magick default.png \
        -alpha off default.jxl
    magick default-5_4.png \
        -alpha off default-5_4.jxl
    magick default-16_9.png \
        -alpha off default-16_9.jxl
    magick default-16_10.png \
        -alpha off default-16_10.jxl
    magick default-dark.png \
        -alpha off default-dark.jxl
    magick default-dark-5_4.png \
        -alpha off default-dark-5_4.jxl
    magick default-dark-16_9.png \
        -alpha off default-dark-16_9.jxl
    magick default-dark-16_10.png \
        -alpha off default-dark-16_10.jxl
)

# Hopefully no XML required for the JXL variant
ln -rsf "%{buildroot}%{_datadir}/backgrounds/images/default.jxl" "%{buildroot}%{_datadir}/backgrounds/default.jxl"
ln -rsf "%{buildroot}%{_datadir}/backgrounds/images/default-dark.jxl" "%{buildroot}%{_datadir}/backgrounds/default-dark.jxl"
# END HACK

%files
%license COPYING

%files common
%{_datadir}/backgrounds/ultramarine-linux/
%{_datadir}/glib-2.0/schemas/30_default_backgrounds.gschema.override
%{_datadir}/wallpapers/Ultramarine*/metadata.json

%files gnome
%{_datadir}/gnome-background-properties/ultramarine-wallpapers-extras.xml
%{_datadir}/gnome-background-properties/ultramarine.xml
%exclude %{_datadir}/gnome-background-properties/41-community-extras.xml

%files kde
%{_datadir}/wallpapers/*

%files compat
%dir %{_datadir}/backgrounds/images/
%{_datadir}/backgrounds/images/default*
%{_datadir}/backgrounds/default.png
%{_datadir}/backgrounds/default-dark.png
%{_datadir}/backgrounds/default.xml
%{_datadir}/backgrounds/default.jxl
%{_datadir}/backgrounds/default-dark.jxl


%changelog
%autochangelog -p -l 5 -s -c -o $PWD/ultramarine-backgrounds.spec
