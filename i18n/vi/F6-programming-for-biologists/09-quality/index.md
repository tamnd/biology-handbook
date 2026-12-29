---
title: Chất lượng
source: content/F6-programming-for-biologists/09-quality/index.md
source_hash: "9a162663"
translator: agent:f6-ch09
reviewed_by: ""
---

::: figure fig:f6-09-opening-plate {fig=f6-09-opening-plate width=1 alt="Góc trên bên trái là phage lambda, một virus có đầu sáu góc và đuôi dài. Bên cạnh là một thanh dài, tức là một đoạn đọc có 154 chữ cái, với một ô cửa sổ mở ra hàng 28 chữ cái, từ 112 đến 139. Trên mỗi chữ cái có một cột đỏ cho thấy xác suất chữ cái ấy sai. Bên dưới là hệ gene với cùng các chữ cái, trừ hai chỗ được đánh dấu 120 và 136: ở đó đoạn đọc có T, còn hệ gene có A và G."}
Một chiếc máy đã đọc 154 chữ cái trong DNA của phage lambda và nói, với từng chữ cái, nên ngờ đến mức nào. Các cột đỏ là mức ngờ của nó. Hai chữ cái khác với hệ gene đã công bố [@foley2023; @sanger1982].
:::

Một giọt nước nhỏ chứa DNA của phage lambda, một virus của vi khuẩn. Có người đặt giọt nước vào một chiếc máy đọc DNA. Vài giờ sau, virus đã thành một tệp văn bản: những hàng A, C, G và T, cắt thành từng đoạn ngắn. Dưới mỗi hàng có thêm một hàng kí hiệu lạ, chẳng hạn `>>A1A1DFFF@B1AE1F1A1`. Trông như có con mèo vừa đi qua bàn phím.

Những kí hiệu ấy là phần trung thực của tệp. Mỗi kí hiệu nói nên ngờ chữ cái phía trên nó đến mức nào.

Hãy lấy đoạn số 64, đoạn có trong @fig:f6-09-opening-plate. Nó có 154 chữ cái. Các kí hiệu của nó báo trước rằng 1,84 chữ cái bị sai, tức là khoảng hai. Chúng không nói là hai chữ nào. Với virus này ta tra được, vì cả hệ gene gồm 48 502 chữ cái đã được công bố năm 1982 [@sanger1982]. Đặt dọc theo hệ gene, đoạn này khớp từ chữ cái 44 033 trở đi, và nó khác ở hai chỗ, chữ cái 120 và chữ cái 136. Lời báo trước đã đúng.

Bây giờ hãy lấy DNA của một con bọ cánh cứng mà chưa ai từng đọc, hoặc của một vi khuẩn trong suối nước nóng. Không có trang nào để tra, và các kí hiệu lạ là tất cả những gì bạn có. Bạn có thể tin một chữ cái đến đâu, và bạn để riêng những đoạn nào?

## Mục tiêu

Sau chương này bạn có thể:

- nói một chiếc máy biến DNA thành chữ cái ra sao, và vì sao nó mắc lỗi;
- đọc một tệp các đoạn đọc trình tự bằng chương trình, mỗi lần bốn dòng;
- đổi một kí hiệu thành điểm và đổi điểm thành xác suất chữ cái sai, bằng tay và bằng chương trình;
- tính xem một đoạn đọc có thể có bao nhiêu chữ cái sai, và nói vì sao điểm trung bình dẫn ta đi nhầm;
- cắt một đoạn đọc, giữ nó hoặc để riêng nó theo một quy tắc, và đếm xem quy tắc ấy làm mất gì;
- phân biệt một lỗi của máy với một thay đổi có thật trong DNA.

## Bạn đã sẵn sàng chưa?

Các câu hỏi này lấy từ các chương trước của tập này và từ tập F4. Đáp án ở phần đầu của lời giải.

::: check chk:f6-09-ready
1. Ô `dna` chứa văn bản `GATTACA`. `dna[0]` và `len(dna)` là gì? (Chương 3, Rẽ nhánh và vòng lặp.)
2. `lines.Scan()` làm gì, và nó trả lời gì khi tới cuối tệp? (Chương 7, Tệp và bảng.)
3. `letters[:4]` là gì khi `letters` chứa `GATTACA`? (Chương 5, Nhiều thứ cùng lúc.)
4. Hãy viết trình tự bổ sung đảo ngược của `GATTAC`. (Chương 8, Trình tự.)
5. Một chiếc túi có một hạt đậu đỏ và 99 hạt trắng. Bạn rút một hạt rồi bỏ lại, 200 lần. Bạn chờ đợi bao nhiêu hạt đỏ? (Tập F4.)
:::

## Bản đồ của chương

@fig:f6-09-chapter-map cho thấy đường đi.

::: figure fig:f6-09-chapter-map {fig=f6-09-chapter-map width=1 alt="Một con đường có bảy trạm đánh số và một hình nhỏ ở mỗi trạm: chiếc máy, bốn dòng, một kí hiệu, cộng, dọc đoạn đọc, cắt hay giữ, và hệ gene với một virus."}
Bảy trạm, mỗi mục một trạm, từ tấm kính của @sec:how-a-machine-reads-dna tới virus của @sec:does-the-read-fit-the-genome.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Hai đoạn, mỗi đoạn mười chữ cái, có cùng điểm trung bình là 20. Bạn có phải chờ đợi cùng một số chữ cái sai ở cả hai không?
2. Bạn nghĩ một đoạn đọc có nhiều lỗi hơn ở đâu: ở đầu, ở giữa hay ở cuối?
3. Một người cẩn thận để riêng mọi đoạn đọc đáng ngờ. Việc ấy làm mất gì, nếu có?

@sec:add-chances-not-scores trả lời câu thứ nhất, @sec:doubt-along-the-read trả lời câu thứ hai, và @sec:does-the-read-fit-the-genome trả lời câu thứ ba.
