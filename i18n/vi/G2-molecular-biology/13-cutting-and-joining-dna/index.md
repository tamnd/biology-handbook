---
title: Cắt và nối DNA
source: content/G2-molecular-biology/13-cutting-and-joining-dna/index.md
source_hash: "8598785b"
translator: agent:g2-ch13
reviewed_by: ""
---

::: figure fig:g2-13-opening-plate {fig=g2-13-opening-plate width=1 alt="Bên trái, một lọ thuỷ tinh nhỏ có nhãn ghi insulin. Bên phải, một tế bào dài hai đầu tròn, vẽ to. Một sợi xám rối đầy phần giữa của nó, đó là nhiễm sắc thể. Quanh sợi ấy có năm vòng xám nhỏ, là các plasmid, và mỗi vòng có một đoạn ngắn màu cam."}
Một lọ insulin, và loại tế bào làm ra nó. Đoạn màu cam trong mỗi vòng là một gene do con người đặt vào. Đây là hình vẽ. Các vòng to hơn thật rất nhiều.
:::

Một buổi tối tháng 11 năm 1972, vài nhà khoa học đi bộ dọc bờ biển gần bãi Waikiki ở Honolulu. Họ đến đó dự một cuộc họp về các vòng DNA trong vi khuẩn. Stanley Cohen nghiên cứu những vòng như thế, còn Herbert Boyer nghiên cứu một enzyme cắt DNA. Bên mấy chiếc bánh kẹp, họ vẽ một kế hoạch lên khăn giấy: cắt hai vòng, nối các đoạn lại, và để một vi khuẩn sao chép kết quả [@cohen2013].

Vài tháng sau, kế hoạch ấy đã thành công. Chưa đầy hai năm sau nữa, trong một lá thư công khai, các nhà khoa học đề nghị nhau dừng một số thí nghiệm loại này. Và tháng 10 năm 1982, mười năm sau buổi đi bộ, thuốc đầu tiên làm theo cách ấy được phê duyệt: insulin người, lấy từ vi khuẩn [@riggs2021].

Cho tới lúc đó, người ta có thể lai một gene, lập bản đồ nó và gây đột biến cho nó. Người ta không thể lấy nó ra và cầm trong tay. Một nhiễm sắc thể có hàng triệu chữ, và một gene là một đoạn ngắn ở giữa, hai đầu không có dấu gì. **Làm sao lấy một gene ra khỏi một nhiễm sắc thể, và làm sao có đủ nó để nghiên cứu?**

Câu trả lời có bốn hành động: cắt, xếp, nối, sao chép. Không ai thiết kế dụng cụ cho các hành động này. Tất cả đều được tìm thấy trong vi khuẩn, nơi chúng có việc khác.

## Mục tiêu

Sau chương này bạn có thể:

- nói một enzyme cắt giới hạn làm gì cho vi khuẩn sinh ra nó, và vì sao nó để yên DNA của chính tế bào mình;
- tính xem một vị trí cắt có độ dài cho trước xuất hiện bao lâu một lần trong DNA ngẫu nhiên, và so với một số đếm thật;
- đọc độ dài của một đoạn DNA trên gel nhờ một cái thước;
- suy ra thứ tự các chỗ cắt trên một vòng từ độ dài của các đoạn;
- giải thích đầu dính và DNA ligase nối hai DNA như thế nào, và thí nghiệm năm 1973 cho thấy việc nối đã thành công ra sao;
- kể lại điều gì được quyết định ở Asilomar năm 1975, và ai không có tiếng nói trong đó;
- giải thích vi khuẩn đã làm ra insulin người bằng cách nào, và những bước nào vẫn cần đến hoá học.

Chương này kể nguyên lí và lịch sử. Nó không có công thức nào để làm việc với tế bào sống. Các phương pháp ở Tập F7, dành cho phòng thí nghiệm.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu sau câu hỏi. Các câu trả lời nằm ở đầu phần lời giải.

::: check chk:g2-13-ready
1. Một mạch DNA đọc là 5'-GGATCA-3'. Hãy viết mạch kia từ đầu 5' của nó. (Chương 2, Chuỗi xoắn kép.)
2. Với bốn chữ A, C, G và T, bạn viết được bao nhiêu từ sáu chữ khác nhau? (Chương 2, Chuỗi xoắn kép.)
3. Một phage nhân lên được trong loại tế bào nào, và phần nào của phage đi vào tế bào? (Chương 1, Gene làm bằng gì.)
4. Một enzyme cắt một loại liên kết trong một loại phân tử. Phần nào của enzyme quyết định điều này? (Tập M1, Chương 10.)
5. Insulin hoạt động trong máu có hai chuỗi. Cái gì giữ chúng với nhau? (Tập M1, Chương 3.)
:::

## Bản đồ của chương

@fig:g2-13-chapter-map chỉ đường đi. Các mục 1 đến 3 cho bạn các *công cụ*: những enzyme biết cắt, một cách xếp các đoạn, và những đầu DNA tìm thấy nhau. Các mục 4 đến 6 kể các công cụ ấy đã *thay đổi* gì: một vòng mang một gene lạ, một lá thư đề nghị tạm dừng, và một loại thuốc.

::: figure fig:g2-13-chapter-map {fig=g2-13-chapter-map width=1 alt="Sáu ô có đánh số xếp thành hai hàng, nối bằng mũi tên. Hàng đầu, các công cụ: 1 enzyme biết cắt, với một enzyme trên DNA; 2 xếp theo độ dài, với các vạch trên gel; 3 đầu dính, với một đoạn xám và một đoạn cam. Hàng hai, chúng đã thay đổi gì: 4 một vòng, với một plasmid; 5 một lá thư, với một tờ giấy có chữ kí; 6 insulin, với một lọ nhỏ."}
Đường đi qua chương. Các con số là số của các mục.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Một enzyme cắt DNA ở mỗi chỗ nó gặp sáu chữ GAATTC. Vi khuẩn làm ra enzyme này có khoảng 4,6 triệu chữ DNA. Bạn chờ đợi bao nhiêu chỗ như thế, và vì sao vi khuẩn vẫn sống?
2. Bạn cắt một vòng DNA bằng hai enzyme, mỗi enzyme cắt vòng một lần. Bạn được mấy đoạn? Từ độ dài của chúng, bạn có biết hai chỗ cắt nằm ở đâu trên vòng không?

@sec:an-enzyme-that-cuts-at-six-letters trả lời câu hỏi thứ nhất, và @sec:pieces-sorted-by-length trả lời câu hỏi thứ hai.
