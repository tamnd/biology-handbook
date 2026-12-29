---
title: Ghi chú
source: content/F6-programming-for-biologists/08-sequences/notes.md
source_hash: "10d805e0"
translator: agent:f6-ch08
reviewed_by: ""
---

## Nói về nó

1. Chương trình của bạn đánh dấu một khung 40 codon không có trong bản ghi. Một bạn cùng lớp sẽ vứt nó đi, một bạn khác sẽ thử nó trong phòng thí nghiệm. Bạn sẽ hỏi gì trước khi quyết định?
2. Bản ghi công khai của phage lambda có lỗi. Gene *cI*, gene giữ cho virus nằm yên trong vật chủ, đứng ở đó dưới tên của một gene khác, *rexb*. Ai nên sửa một bản ghi như thế, và người đọc làm sao biết được rằng có điều gì đó đã bị thay đổi?

Một việc để thử: viết một từ bằng 20 chữ cái của các amino acid, chẳng hạn `SEA` hoặc `CHEESE`, rồi viết một trong các văn bản DNA của nó. Đưa đoạn DNA cho một người bạn cùng với bánh xe codon. Người bạn sẽ tìm lại được từ ấy. Sau đó hãy bảo người bạn bắt đầu từ chữ cái thứ hai.

## Lịch sử

Những chữ cái đầu tiên của lambda đến trước cả bộ rất lâu. Năm 1971, R. Wu và E. Taylor công bố mười hai base không có cặp đôi ở mỗi đầu [@wu1971]. Mười một năm sau, Frederick Sanger và các cộng sự có được tất cả [@sanger1982].

Năm 1961, cũng năm có thí nghiệm về các nhóm ba, Marshall Nirenberg và Heinrich Matthaei đưa cho một hỗn hợp lấy từ các tế bào vỡ một thông điệp chỉ có một loại base. Nó dựng nên một chuỗi chỉ có một loại amino acid [@nirenberg1961].

## Nơi ý tưởng được dùng

Chương 9, Chất lượng, tìm các đoạn đọc thật của phage lambda trong hệ gene của chương này. Để làm việc đó bạn cần trình tự bổ sung đảo ngược, vì một đoạn đọc có thể đến từ mạch nào cũng được. Chương 11, Xúc xắc, mở chiếc hộp `random.Shuffle`. Chương 13, Tốc độ, tìm trong cũng hệ gene ấy theo một cách nhanh hơn.

Việc tìm gene và so sánh các trình tự được kể trong Tập G5, và cách một tế bào đọc DNA của nó trong Tập G2.

## Sách khác

- *The Go Programming Language*, của Alan Donovan và Brian Kernighan, có một mục về văn bản và byte đi xa hơn mục của chúng ta [@donovan2015].
- Các trang của gói `strings` và gói `bufio` liệt kê các công cụ của chúng, kèm các ví dụ ngắn [@gostrings2026; @gobufio2026].

## Các bài báo chính

- F. Sanger và các cộng sự, "Nucleotide sequence of bacteriophage λ DNA" (1982), là nguồn của tệp chúng ta dùng [@sanger1982].
- S. R. Casjens và R. W. Hendrix, "*Bacteriophage lambda*: Early pioneer and still relevant" (2015), kể các gene làm việc gì, và được đọc miễn phí [@casjens2015].
- X. Liu và các cộng sự, "High-resolution view of bacteriophage lambda gene expression by ribosome profiling" (2013), cho thấy tế bào đọc những gì, và được đọc miễn phí [@liu2013].
