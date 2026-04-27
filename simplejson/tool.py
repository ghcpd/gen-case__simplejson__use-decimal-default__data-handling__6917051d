r"""Command-line tool to validate and pretty-print JSON

Usage::

    $ echo '{"json":"obj"}' | python -m simplejson.tool
    {
        "json": "obj"
    }
    $ echo '{ 1.2:3.4}' | python -m simplejson.tool
    Expecting property name: line 1 column 2 (char 2)

"""
import argparse
import sys
import simplejson as json

def main():
    parser = argparse.ArgumentParser(
        description='Validate and pretty-print JSON')
    parser.add_argument('infile', nargs='?', default='-',
                        help='Input file (default: stdin)')
    parser.add_argument('outfile', nargs='?', default='-',
                        help='Output file (default: stdout)')
    parser.add_argument('--sort-keys', action='store_true', default=True,
                        help='Sort output keys (default: True)')
    parser.add_argument('--no-sort-keys', action='store_false', dest='sort_keys',
                        help='Do not sort output keys')
    parser.add_argument('--indent', default='    ',
                        help='Indentation string (default: 4 spaces)')
    parser.add_argument('--no-indent', action='store_const', const=None,
                        dest='indent', help='Compact output (no indentation)')
    parser.add_argument('--use-decimal', action='store_true', default=True,
                        help='Use Decimal for floats (default: True)')
    parser.add_argument('--no-use-decimal', action='store_false',
                        dest='use_decimal',
                        help='Use float instead of Decimal')
    parser.add_argument('--allow-nan', action='store_true', default=False,
                        help='Allow NaN/Infinity values')
    parser.add_argument('--ensure-ascii', action='store_true', default=True,
                        help='Escape non-ASCII characters (default: True)')
    parser.add_argument('--no-ensure-ascii', action='store_false',
                        dest='ensure_ascii',
                        help='Allow non-ASCII characters in output')
    args = parser.parse_args()

    if args.infile == '-':
        infile = sys.stdin
    else:
        infile = open(args.infile, 'r')
    if args.outfile == '-':
        outfile = sys.stdout
    else:
        outfile = open(args.outfile, 'w')

    with infile:
        try:
            obj = json.load(infile,
                            object_pairs_hook=json.OrderedDict,
                            use_decimal=args.use_decimal)
        except ValueError:
            raise SystemExit(sys.exc_info()[1])
    with outfile:
        json.dump(obj, outfile,
                  sort_keys=args.sort_keys,
                  indent=args.indent,
                  use_decimal=args.use_decimal,
                  ensure_ascii=args.ensure_ascii,
                  allow_nan=args.allow_nan)
        outfile.write('\n')


if __name__ == '__main__':
    main()
