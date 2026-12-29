---
title: Hoàn thiện RNA
source: content/G2-molecular-biology/06-rna-processing/index.md
source_hash: "ec6cf5a5"
translator: agent:g2-ch06
reviewed_by: ""
---

::: figure fig:g2-06-opening-plate {fig=g2-06-opening-plate width=1 alt="Một sợi DNA mảnh màu xanh chạy ngang nền xám, từ đầu 3' ở bên trái đến đầu 5' ở bên phải. Một bản tin màu cam nằm dọc theo phần giữa của nó. Giữa các mảnh đầu tiên của bản tin, DNA rời bản tin thành ba vòng: một vòng nhỏ ghi chữ A, một vòng to hơn ghi chữ B và một vòng lớn ghi chữ C. Hai đầu của bản tin buông tự do, đầu 5' ở bên trái và đầu 3' ở bên phải. Một thanh cho biết độ dài 1 000 base."}
Một mạch DNA của adenovirus, bắt cặp với một trong các bản tin của nó. Ba vòng là những đoạn DNA không có bạn cặp trong bản tin. Đây là hình vẽ theo các độ dài đo năm 1977. Những mảnh ngắn của bản tin ở bên trái vòng C được vẽ dài hơn thật để bạn nhìn thấy chúng.
:::

Năm 1977, hai nhóm ở bờ đông nước Mỹ cùng nhìn vào một loại virus, và cả hai gặp một điều nhỏ không khớp. Đó là một adenovirus, một trong những virus làm người ta cảm lạnh. Các bản tin của nó bắt cặp với DNA của nó, đúng như một bản tin phải làm. Chỉ có mẩu đầu tiên của mỗi bản tin thò ra ngoài, như một sợi chỉ tuột.

Có lẽ bản tin bị hỏng đôi chút? Nhưng lần nào cái đầu ấy cũng thò ra, hết bản tin này đến bản tin khác, và luôn ở phía trước.

Thế là hai nhóm đưa cho bản tin một đoạn DNA dài hơn để bắt cặp, rồi nhìn lại bằng kính hiển vi điện tử. Bây giờ cái đầu tuột đã tìm được bạn cặp. Nó nằm trên DNA ở cách xa phần còn lại, tại ba chỗ rời nhau. Giữa những chỗ ấy DNA dựng lên thành vòng, như bạn thấy ở @fig:g2-06-opening-plate.

Vi khuẩn đã dạy một bài học khác. Ở đó bản tin là bản sao trơn tru của một đoạn DNA, từ đầu đến cuối. Còn đây là một bản tin có những chữ cái đứng cạnh nhau mà lại đến từ những nơi cách nhau hàng nghìn chữ. **Làm sao tế bào tạo ra một bản tin từ những mảnh nằm xa nhau trong gene?**

Bạn sẽ thấy rằng bản sao RNA đầu tiên trong một tế bào có nhân mới chỉ là bản nháp. Một cái mũ được đội lên đầu nó, một cái đuôi được gắn vào cuối, và những đoạn dài ở giữa bị cắt bỏ. Bạn sẽ theo dõi các nhát cắt đến từng nguyên tử. Rồi bạn sẽ tự tay làm lấy, trên trình tự thật của một gene người, bằng một cây bút chì.

## Mục tiêu

Sau chương này bạn có thể:

- đọc các vòng trong hình vẽ một RNA bắt cặp với DNA, và nói những phần nào của gene vắng mặt trong bản tin;
- vẽ mối nối giữa mũ và bản tin, và nói vì sao một enzyme ăn RNA từ đầu 5' phải dừng ở đó;
- giải thích làm sao một cái đuôi toàn chữ A mọc được mà không có khuôn, và nhờ đâu ta biết nó quan trọng;
- theo dõi hai bước cắt nối bằng mũi tên, và đếm số liên kết bị bẻ gãy và được tạo ra;
- nói các RNA của thể cắt nối làm gì, và kể thí nghiệm đã cho thấy điều đó với U1;
- tìm các exon của beta-globin người trong trình tự của nó, và nối chúng lại đúng khung đọc;
- dùng một gene có thật để cho thấy hai protein khác nhau đến từ một đoạn DNA như thế nào.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:g2-06-ready
1. Trong một mạch RNA, một phosphate nối hai carbon nào của các đường? (Tập F3, Các phân tử của sự sống.)
2. Tác nhân ái nhân là gì, và một mũi tên cong cho thấy điều gì? (Tập F3, Mũi tên cong.)
3. RNA polymerase gắn đơn vị mới vào đầu nào của RNA? (Chương 5, Phiên mã.)
4. Hãy viết RNA bắt cặp với 5'-GUAAGU-3', từ đầu 5' đến đầu 3' của chính nó. (Chương 2, Chuỗi xoắn kép.)
5. Chuỗi beta của haemoglobin người trưởng thành có bao nhiêu amino acid? (Tập M1, Haemoglobin đổi trạng thái.)
:::

## Bản đồ của chương

@fig:g2-06-chapter-map cho thấy lối đi. Mục 4 và mục 5 kể cùng một sự việc hai lần, lần đầu như hoá học, lần sau như công việc của một bộ máy. Các gene ở mục 6 và mục 7 đều có thật.

::: figure fig:g2-06-chapter-map {fig=g2-06-chapter-map width=1 alt="Một bản đồ có bảy ô đánh số trong bốn hàng, nối với nhau bằng mũi tên từ trên xuống dưới. Phát hiện: 1 vòng DNA. Hai đầu: 2 cái mũ và 3 cái đuôi. Khúc giữa: 4 hai bước và 5 bộ máy. Một gene: 6 trong bản ghi và 7 hai bản tin. Mỗi ô có một hình vẽ nhỏ về chủ đề của nó."}
Lối đi qua chương. Các số là các mục, và các mũi tên cho biết thứ tự.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Người ta cho một bản tin hoàn chỉnh bắt cặp với DNA kép chứa cả gene. Ở giữa gene có một đoạn mà bản tin không có. Kính hiển vi sẽ cho thấy gì ở chỗ này?
2. Một cái đuôi khoảng 100 chữ A đứng ở cuối bản tin. Dãy 100 chữ T dùng để sao ra nó nằm ở đâu trong DNA?
3. Một intron bị cắt ra ở ngay giữa một codon, giữa chữ thứ hai và chữ thứ ba. Codon này có mất không?

@sec:loops-under-the-microscope trả lời câu thứ nhất, @sec:a-tail-at-the-end trả lời câu thứ hai, và @sec:beta-globin-in-the-record trả lời câu thứ ba.
