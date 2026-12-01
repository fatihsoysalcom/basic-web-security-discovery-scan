# Basic Web Security Discovery Scan

This Python script performs a rudimentary web security discovery scan. It checks a target URL for common security headers like X-Frame-Options and Content-Security-Policy, which are crucial for a strong security posture. Additionally, it attempts to discover common reconnaissance files such as `robots.txt` and `sitemap.xml`, simulating an initial step in a bug bounty reconnaissance phase.

## Language

`python`

## How to Run

Save the code as `main.py`. Run from your terminal: `python main.py https://www.example.com`

## Original Article

This example accompanies the Turkish article: [Bug Bounty Serüveni: Intigriti, Kali Linux ve Yapay Zeka Destekli Keşif](https://fatihsoysal.com/blog/bug-bounty-seruveni-intigriti-kali-linux-ve-yapay-zeka-destekli-kesif/).

## License

MIT — see [LICENSE](LICENSE).
