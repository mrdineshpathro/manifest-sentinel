#!/usr/bin/env perl
# aapt-permissions.pl - extract permissions from `aapt dump` output.
#
# Usage:
#   aapt dump permissions app.apk | ./perl/aapt-permissions.pl
#   ./perl/aapt-permissions.pl --file dump.txt [--json] [--summary]
#   ./perl/aapt-permissions.pl --self-test
#
# Handles the two common transcript dialects:
#   * aapt  (legacy):  uses-permission: name='android.permission.CAMERA'
#                      permission: name='com.example.ADMIN' protectionLevel=signature
#   * aapt2:           uses-permission: name='android.permission.CAMERA'
#                      permission: com.example.ADMIN protectionLevel=signature
#
# Exit codes: 0 = parsed (with or without permissions), 1 = dangerous
# permissions found (only with --fail-on-dangerous), 2 = usage/IO error.
use strict;
use warnings;
use Getopt::Long qw(GetOptions);
use JSON::PP ();

my $JSON = JSON::PP->new->canonical->pretty;

my %DANGEROUS = map { $_ => 1 } qw(
    READ_CALENDAR WRITE_CALENDAR CAMERA READ_CONTACTS WRITE_CONTACTS
    GET_ACCOUNTS ACCESS_FINE_LOCATION ACCESS_COARSE_LOCATION
    ACCESS_BACKGROUND_LOCATION RECORD_AUDIO READ_PHONE_STATE CALL_PHONE
    READ_CALL_LOG WRITE_CALL_LOG ADD_VOICEMAIL USE_SIP BODY_SENSORS
    SEND_SMS RECEIVE_SMS READ_SMS RECEIVE_WAP_PUSH RECEIVE_MMS
    READ_EXTERNAL_STORAGE WRITE_EXTERNAL_STORAGE READ_MEDIA_IMAGES
    READ_MEDIA_VIDEO READ_MEDIA_AUDIO POST_NOTIFICATIONS
);

my %SIGNATURE = map { $_ => 1 } qw(
    INSTALL_PACKAGES DELETE_PACKAGES WRITE_SECURE_SETTINGS READ_LOGS
    SET_DEBUG_APP REBOOT SHUTDOWN BIND_ACCESSIBILITY_SERVICE
    BIND_DEVICE_ADMIN BIND_VPN_SERVICE BIND_NOTIFICATION_LISTENER_SERVICE
    PACKAGE_USAGE_STATS MANAGE_EXTERNAL_STORAGE REQUEST_INSTALL_PACKAGES
    QUERY_ALL_PACKAGES SYSTEM_ALERT_WINDOW
);

my %KIND_LABEL = (
    dangerous_system => 'dangerous',
    signature_system => 'signature',
    system           => 'normal',
    custom           => 'custom',
    unknown          => 'unknown',
);

sub usage {
    print STDERR <<'USAGE';
usage: aapt-permissions.pl [options] [file]

  Reads `aapt dump permissions` / `aapt2 dump permissions` output from a
  file or stdin and extracts every declared and requested permission.

options:
  --file FILE       read FILE instead of stdin
  --json            emit a JSON document
  --summary         print counts per kind instead of every row
  --self-test       run the built-in test suite and exit
  --fail-on-dangerous  exit 1 when a dangerous permission is present
  --help            show this help
USAGE
}

# Normalize a permission name: full, short (CAMERA), permission.CAMERA,
# Manifest.permission.CAMERA, quoted values from aapt output.
sub normalize_name {
    my ($raw) = @_;
    return undef unless defined $raw;
    my $name = $raw;
    $name =~ s/^\s+|\s+$//g;
    $name =~ s/^["']//;
    $name =~ s/["']$//;
    $name =~ s/,$//;
    return undef if $name eq '';
    $name =~ s/^Manifest\.permission\.//;
    $name =~ s/^permission\./android.permission./;
    if ($name !~ /\./) {
        $name = "android.permission.$name";
    }
    return undef unless $name =~ /^[A-Za-z_][A-Za-z0-9_.]*$/;
    return $name;
}

sub classify {
    my ($name) = @_;
    my @parts = split /\./, $name;
    my $short = $parts[-1];
    if ($name =~ /^android\.permission\./) {
        return ('dangerous_system', $short) if $DANGEROUS{$short};
        return ('signature_system', $short) if $SIGNATURE{$short};
        return ('system', $short);
    }
    return ('custom', $short);
}

sub parse_protection_level {
    my ($level) = @_;
    return () unless defined $level;
    my @flags = map { lc } grep { length } split /\|/, $level;
    return @flags;
}

# True when a protection level is effectively normal (auto-granted).
sub effectively_normal {
    my (@flags) = @_;
    return 0 unless @flags;
    return 0 if grep { $_ eq 'signature' || $_ eq 'signatureorsystem' } @flags;
    return scalar(grep { $_ eq 'normal' } @flags) ? 1 : 0;
}

# Parse one transcript. Returns a hash with requests, declarations and warnings.
sub parse_dump {
    my ($text) = @_;
    my (%requested, %declared, @order, @warnings);
    my $package;
    for my $line (split /\r?\n/, defined $text ? $text : '') {
        my $trimmed = $line;
        $trimmed =~ s/^\s+|\s+$//g;
        # legacy aapt prints "package: com.x", newer builds "package: name='com.x'"
        if ($trimmed =~ /^package:\s*(?:name=['"]?)?([A-Za-z0-9_.]+)/) {
            $package = $1;
            next;
        }
        if ($trimmed =~ /^uses-permission(?:-sdk-23|-sdk-m)?:\s*name=(.*)$/) {
            my $raw = $1;
            $raw =~ s/\s+$//;
            my $name = normalize_name($raw);
            if (defined $name) {
                unless ($requested{$name}) {
                    push @order, $name;
                }
                $requested{$name} = 1;
            } else {
                push @warnings, "unparsable uses-permission line: $trimmed";
            }
            next;
        }
        if ($trimmed =~ /^permission:\s*(.*)$/) {
            my $rest = $1;
            my ($name, $level);
            if ($rest =~ /name=['"]?([^'"\s]+)/) {
                $name = $1;
            } elsif ($rest =~ /^([A-Za-z_][A-Za-z0-9_.]*)/) {
                # aapt2 prints "permission: com.x.ADMIN protectionLevel=..."
                $name = $1;
            }
            if ($rest =~ /protectionLevel=([^\s]+)/) {
                $level = $1;
            }
            $name = normalize_name($name) if defined $name;
            if (defined $name) {
                my @flags = parse_protection_level($level);
                $declared{$name} = {
                    name             => $name,
                    protection_level => defined $level ? $level : '',
                    flags            => [@flags],
                    normal           => effectively_normal(@flags) ? 1 : 0,
                };
            } else {
                push @warnings, "unparsable permission declaration: $trimmed";
            }
            next;
        }
    }

    my @requests;
    for my $name (@order) {
        my ($kind, $short) = classify($name);
        push @requests, {
            name        => $name,
            short_name  => $short,
            kind        => $kind,
            label       => $KIND_LABEL{$kind},
            dangerous   => $kind eq 'dangerous_system' ? 1 : 0,
            signature   => $kind eq 'signature_system' ? 1 : 0,
            declared    => exists $declared{$name} ? 1 : 0,
        };
    }

    my @declarations = map { $declared{$_} } sort keys %declared;

    my %counts = (dangerous => 0, signature => 0, normal => 0, custom => 0, total => 0);
    for my $req (@requests) {
        $counts{ $req->{label} }++;
        $counts{total}++;
    }

    return {
        package      => $package,
        requested    => \@requests,
        declared     => \@declarations,
        counts       => \%counts,
        warnings     => \@warnings,
        weak_declared => [map { $_->{name} } grep { $_->{normal} } @declarations],
    };
}

sub render_text {
    my ($parsed) = @_;
    my @out;
    push @out, 'package            : ' . ($parsed->{package} // '(unknown)');
    push @out, sprintf('requested          : %d', scalar @{ $parsed->{requested} });
    push @out, sprintf('  dangerous=%d signature=%d normal=%d custom=%d',
        @{ $parsed->{counts} }{qw(dangerous signature normal custom)});
    push @out, '';
    if (@{ $parsed->{requested} }) {
        push @out, sprintf('%-46s %-11s %-10s %s', 'PERMISSION', 'KIND', 'LABEL', 'DECLARED');
        for my $req (@{ $parsed->{requested} }) {
            push @out, sprintf('%-46s %-11s %-10s %s',
                $req->{name}, $req->{kind}, $req->{label},
                $req->{declared} ? 'yes' : '-');
        }
        push @out, '';
    }
    if (@{ $parsed->{declared} }) {
        push @out, 'declared permissions:';
        for my $decl (@{ $parsed->{declared} }) {
            push @out, sprintf('  %-46s protectionLevel=%s%s',
                $decl->{name},
                length($decl->{protection_level}) ? $decl->{protection_level} : '(normal)',
                $decl->{normal} ? '  <-- weak' : '');
        }
    }
    for my $warning (@{ $parsed->{warnings} }) {
        push @out, "warning: $warning";
    }
    return join("\n", @out) . "\n";
}

sub self_test {
    my $failures = 0;
    my $checks = 0;
    my $check = sub {
        my ($label, $got, $want) = @_;
        $checks++;
        my $g = defined $got ? $got : '<undef>';
        my $w = defined $want ? $want : '<undef>';
        if ($g ne $w) {
            print STDERR "FAIL $label: got '$g' want '$w'\n";
            $failures++;
        }
    };

    my $aapt = <<'DUMP';
package: com.example.vuln
uses-permission: name='android.permission.SEND_SMS'
uses-permission: name='android.permission.ACCESS_FINE_LOCATION'
uses-permission: name='com.example.vuln.CUSTOM'
permission: name='com.example.vuln.ADMIN' protectionLevel=signature
permission: name='com.example.vuln.INBOX_READ' protectionLevel=normal
DUMP
    my $parsed = parse_dump($aapt);
    $check->('package', $parsed->{package}, 'com.example.vuln');
    $check->('total', scalar @{ $parsed->{requested} }, 3);
    $check->('dangerous', $parsed->{counts}{dangerous}, 2);
    $check->('custom', $parsed->{counts}{custom}, 1);
    $check->('declared', scalar @{ $parsed->{declared} }, 2);
    $check->('weak', join(',', @{ $parsed->{weak_declared} }), 'com.example.vuln.INBOX_READ');

    my $aapt2 = <<'DUMP2';
package: com.example.aapt2
uses-permission: name='android.permission.CAMERA'
permission: com.example.aapt2.SIGNED protectionLevel=signature|privileged
DUMP2
    my $p2 = parse_dump($aapt2);
    $check->('aapt2 name', $p2->{declared}[0]{name}, 'com.example.aapt2.SIGNED');
    $check->('aapt2 flags', join(',', @{ $p2->{declared}[0]{flags} }), 'signature,privileged');
    $check->('aapt2 normal', $p2->{declared}[0]{normal}, 0);
    $check->('camera dangerous', $p2->{requested}[0]{label}, 'dangerous');

    $check->('normalize short', normalize_name('CAMERA'), 'android.permission.CAMERA');
    $check->('normalize quoted', normalize_name(q{'android.permission.READ_SMS'}), 'android.permission.READ_SMS');
    $check->('normalize bad', normalize_name('bad;chars'), undef);
    $check->('normalize empty', normalize_name(''), undef);

    $check->('normal level', effectively_normal(parse_protection_level('normal')), 1);
    $check->('signature level', effectively_normal(parse_protection_level('signature')), 0);
    $check->('mixed level', effectively_normal(parse_protection_level('signature|normal')), 0);
    $check->('empty level', effectively_normal(), 0);

    my $empty = parse_dump('');
    $check->('empty total', scalar @{ $empty->{requested} }, 0);
    $check->('empty package', $empty->{package}, undef);

    my $json = JSON::PP->new->canonical->encode($parsed);
    $check->('json roundtrip',
        (decode_json_ok($json) ? 'ok' : 'bad'), 'ok');

    if ($failures) {
        print STDERR sprintf("%d/%d checks failed\n", $failures, $checks);
        return 1;
    }
    print sprintf("aapt-permissions self-test: %d checks passed\n", $checks);
    return 0;
}

sub decode_json_ok {
    my ($json) = @_;
    eval { JSON::PP->new->decode($json); 1 } ? 1 : 0;
}

sub main {
    my ($file, $json, $summary, $self_test, $fail_dangerous, $help);
    GetOptions(
        'file=s'   => \$file,
        'json'     => \$json,
        'summary'  => \$summary,
        'self-test'=> \$self_test,
        'fail-on-dangerous' => \$fail_dangerous,
        'help|h'   => \$help,
    ) or do { usage(); return 2; };
    if ($help) { usage(); return 0; }
    return self_test() if $self_test;

    my $text;
    if (defined $file) {
        open my $fh, '<', $file or do {
            print STDERR "aapt-permissions: cannot read $file: $!\n";
            return 2;
        };
        local $/;
        $text = <$fh>;
        close $fh;
    } else {
        local $/;
        $text = <STDIN>;
    }
    $text = '' unless defined $text;

    my $parsed = parse_dump($text);
    if ($json) {
        print $JSON->encode($parsed);
    } elsif ($summary) {
        my $out = render_summary($parsed);
        print $out;
    } else {
        print render_text($parsed);
    }

    if ($fail_dangerous && $parsed->{counts}{dangerous} > 0) {
        return 1;
    }
    return 0;
}

sub render_summary {
    my ($parsed) = @_;
    my $c = $parsed->{counts};
    my @lines = (
        sprintf('package %s: %d requested (dangerous=%d signature=%d normal=%d custom=%d)',
            $parsed->{package} // '(unknown)', $c->{total},
            $c->{dangerous}, $c->{signature}, $c->{normal}, $c->{custom}),
    );
    if (@{ $parsed->{weak_declared} }) {
        push @lines, 'weak declarations: ' . join(', ', @{ $parsed->{weak_declared} });
    }
    return join("\n", @lines) . "\n";
}

my $exit = main();
exit $exit;
