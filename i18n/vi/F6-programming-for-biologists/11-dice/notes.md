---
title: Ghi chú
source: content/F6-programming-for-biologists/11-dice/notes.md
source_hash: "e73c4640"
translator: agent:f6-ch11
reviewed_by: ""
---

## Nói về nó

1. Một hàng số do quy tắc tạo ra có "ngẫu nhiên" không, nếu không ai phân biệt được nó với xúc xắc đã gieo? Bạn cần thấy điều gì thì mới đổi ý?
2. Một tạp chí có thể đòi số mầm của mọi phân tích có ngẫu nhiên. Việc đó ngăn được điều gì, và không ngăn được điều gì?

Hãy thử việc này với một người bạn: mỗi người viết ra một hàng 100 lần tung đồng xu, N và S, nghĩ ra trong đầu. Rồi tung một đồng xu thật 100 lần. Tìm trong mỗi hàng đoạn dài nhất gồm những chữ giống nhau. Của ai ngắn nhất?

## Lịch sử

Trước khi có máy làm việc này, ngẫu nhiên đến từ sách. Năm 1927, Leonard Tippett công bố một bảng 41 600 chữ số, lấy từ một báo cáo điều tra dân số [@lecuyer2017random].

Trong những năm 1940, John von Neumann đề nghị để máy tính tự làm ra các chữ số theo một quy tắc: bình phương một số rồi lấy các chữ số ở giữa. Quy tắc của ông thường kết thúc trong một cái vòng ngắn [@lecuyer2017random], như bạn sẽ thấy ở @exr:f6-11-middle-square. Ông không hề ảo tưởng về nó. Ai làm ra chữ số ngẫu nhiên bằng số học, ông viết, là đang sống "in a state of sin", trong tội lỗi [@vonneumann1951random].

Năm 1979, Bradley Efron biến máy tính thành một công cụ để hỏi xem một kết quả chắc chắn đến đâu [@efron1979bootstrap].

## Ý này được dùng ở đâu

- Người ta vẽ một cây tiến hoá từ một bảng các chữ DNA. Năm 1985, Joseph Felsenstein đề nghị rút lại các cột của bảng này, có trả lại, mỗi lần dựng một cây, và đếm xem một nhánh trở lại bao nhiêu lần [@felsenstein1985bootstrap]. Con số bên các nhánh của nhiều cây đã công bố chính là số đếm ấy.
- Một mô phỏng quần thể gieo xúc xắc cho mỗi lần sinh và mỗi lần chết. Chương 12, Một thế giới nhỏ, làm việc đó.

## Sách khác

- *An Introduction to the Bootstrap*, của Bradley Efron và Robert Tibshirani [@efron1994book].
- *The Go Programming Language* là cuốn sách về toàn bộ ngôn ngữ [@donovan2015]. Nó ra đời trước gói `math/rand/v2`.

## Các bài báo chính

- Bài báo đã đặt tên cho *bootstrap* [@efron1979bootstrap].
- Nơi nó đúng và nơi nó sai [@bickel1981bootstrap], và một phương pháp dùng mẫu rút lại nhỏ hơn, giúp được trong một số trường hợp ấy [@bickel2008extrema].
- Xúc xắc của Weldon, được một cỗ máy gieo lại [@labby2009dice], và một cái nhìn về cả hai loạt gieo [@dimitriadis2016dice].
- Chim cánh cụt ở trạm Palmer [@gorman2014] và bảng số liệu mở của chúng [@horst2020].
