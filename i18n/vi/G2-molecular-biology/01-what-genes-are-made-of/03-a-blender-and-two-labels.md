---
title: Một máy xay và hai nhãn
source: content/G2-molecular-biology/01-what-genes-are-made-of/03-a-blender-and-two-labels.md
source_hash: "253531f5"
translator: agent:g2-ch01
reviewed_by: ""
---

Một chiếc máy xay nhà bếp đứng trên bàn thí nghiệm. Bên trong là chất lỏng đục có vi khuẩn, và trên các vi khuẩn có virus bám. Có người bấm nút và để máy chạy vài phút. Tám năm sau bài báo của Avery, Alfred Hershey và Martha Chase dùng cái máy này để hỏi một virus đưa gì vào tế bào [@hershey1952].

## Một virus có hai phần

::: definition def:g2-01-bacteriophage (Thực khuẩn thể) {lean="none: a term of biology"}
Một **thực khuẩn thể**, gọi tắt là phage, là một virus lây nhiễm vi khuẩn.
:::

Phage của họ là T2, *Enterobacteria phage T2*, lây nhiễm vi khuẩn đường ruột *Escherichia coli*. Phage không phải là tế bào. Nó không có màng, không có ribosome, và nằm trong một cốc nước thì nó chẳng làm gì. @fig:g2-01-phage-in-section cho thấy hai phần của nó. Bên ngoài là lớp vỏ protein, có dạng một cái đầu và một cái đuôi với những sợi mảnh. Trong đầu là một sợi DNA dài. T2 có \num{phage-t2-genome} cặp base [@enaphaget2], và nếu kéo thẳng chúng dài 56 µm. Đầu của T4, họ hàng gần của nó, dài 0,12 µm và rộng 0,086 µm [@rao2010]. Vậy sợi DNA phải gấp đi gấp lại vài trăm lần.

::: figure fig:g2-01-phage-in-section {fig=g2-01-phage-in-section width=1 alt="Bên trái: một phage cắt dọc. Đầu sáu cạnh có vách bằng protein, chứa đầy một sợi DNA gấp khúc, rồi một cái đuôi rỗng trong bao, một tấm ở đầu dưới và sáu sợi gập đứng trên thành của một vi khuẩn. Nhãn: đầu, DNA, đuôi, sợi đuôi, thành của tế bào. Bên phải, hai khung nhỏ. Trên: một đoạn chuỗi protein trong đó một hạt trên hai mươi mang chữ S. Dưới: một đoạn DNA trong đó mỗi hạt mang chữ P."}
Phage T2 trên thành của một vi khuẩn, cắt dọc, và chỗ của hai nhãn. Sulfur có trong hai trên hai mươi amino acid của protein và không có trong DNA. Phosphorus có trong mỗi nucleotide của DNA và hầu như không có trong vỏ. Các phần không theo cùng tỉ lệ với thành tế bào.
:::

Dưới kính hiển vi điện tử người ta thấy phage bám vào tế bào bằng đuôi. Nửa giờ sau tế bào vỡ ra và thả ra một trăm phage mới hoặc hơn. Vậy phải có thứ gì đó đi vào, mang theo chỉ dẫn cho cả một phage. Đó là protein, là DNA, hay là nguyên cả con phage?

Bạn không nhìn thấy nó đi vào. Nhưng bạn có thể đánh dấu nó.

## Mỗi phần một nguyên tố

::: definition def:g2-01-radioactive-label (Nhãn phóng xạ) {lean="none: a term of laboratory work"}
Một **nhãn phóng xạ** là một [[isotope|đồng vị]] không bền thay chỗ cho đồng vị thường gặp của cùng nguyên tố trong một phân tử. Nó có tính chất hoá học như nhau, và bức xạ của nó cho biết phân tử đi đâu.
:::

Nguyên tố nào có trong protein mà không có trong DNA? Hãy nhìn các đơn vị cấu tạo. Carbon, hydrogen, oxygen và nitrogen có ở cả hai, nên ở đây chúng vô dụng. Nhưng methionine và cysteine chứa sulfur, còn DNA thì không có. Và DNA có một nguyên tử phosphorus trong mỗi nucleotide, còn vỏ thì gần như không có. Vậy sulfur-35 đánh dấu protein, và phosphorus-32 đánh dấu DNA. Một mẻ phage được nuôi trên vi khuẩn đã ăn ³⁵S, và một mẻ khác trên vi khuẩn có ³²P.

::: example ex:g2-01-fading-labels (Một cái nhãn phai dần)
Phosphorus-32 có [[half-life|thời gian bán huỷ]] 14,3 ngày, và sulfur-35 là 87,4 ngày [@uvmradionuclides]. Một mẫu phage nằm chờ trong tủ lạnh 28,6 ngày. Mỗi nhãn còn lại bao nhiêu phần?

*Phosphorus.* Thời gian chờ là $28.6/14.3 = 2$ lần bán huỷ. Vậy còn lại $(1/2)^2 = 0.25$, một phần tư.

*Sulfur.* Thời gian chờ là $28.6/87.4 = 0.327$ lần bán huỷ. Vậy còn lại $(1/2)^{0.327} = 0.80$.

Nếu so sánh số đếm thô của hai mẫu, bạn sẽ tưởng phosphorus đã thất lạc. Cách chữa là giữ một phần nguyên vẹn của mỗi mẻ và đếm nó cùng ngày với phần còn lại. Khi đó mỗi kết quả là một phần của tổng số trong ngày ấy, như các kết quả trong mục này.
:::

## Máy xay làm gì

Công việc có bốn bước, và @fig:g2-01-blender-strip vẽ chúng lần lượt.

::: figure fig:g2-01-blender-strip {fig=g2-01-blender-strip width=1 alt="Bốn khung trong một hàng. 1, bám: các phage có vỏ đánh dấu và DNA đánh dấu đứng bằng đuôi trên một vi khuẩn. 2, vào: DNA đã đi qua đuôi vào tế bào và các vỏ rỗng ở lại bên ngoài. 3, xay: một lưỡi dao quay, các vỏ rỗng bị giật ra và trôi trong chất lỏng. 4, quay: một ống li tâm có vi khuẩn lắng thành cặn ở đáy, giữ phần lớn phosphorus, và chất lỏng ở trên có các vỏ, giữ phần lớn sulfur."}
Thí nghiệm trong bốn bước. Trong công việc thật, mỗi mẻ phage chỉ có một trong hai nhãn. Hình vẽ cả hai phần trong mỗi phage để bạn theo dõi chúng cùng lúc.
:::

Các phage bám vào tế bào. Vài phút sau máy xay chạy. Dòng chất lỏng chuyển động kéo mọi thứ nhô ra khỏi tế bào, và những cái đuôi mảnh bị gãy hoặc tuột ra. Rồi máy li tâm tách thứ nặng khỏi thứ nhẹ. Vi khuẩn xuống đáy, còn các vỏ rỗng ở lại trong chất lỏng phía trên.

Bây giờ mỗi ý tưởng đưa ra tiên đoán của nó, và đó là cái hay của kế hoạch này.

::: compare cmp:g2-01-rival-ideas (Ba ý tưởng, ba tiên đoán)
| | Sulfur sau khi xay | Phosphorus sau khi xay | Sự lây nhiễm sau đó |
| --- | --- | --- | --- |
| Protein đi vào | ở cùng tế bào | trong chất lỏng | tiếp tục |
| DNA đi vào | trong chất lỏng | ở cùng tế bào | tiếp tục |
| Cả con phage đi vào | ở cùng tế bào | ở cùng tế bào | tiếp tục |
:::

Cột cuối quan trọng không kém hai cột kia. Nếu máy xay làm ngừng sự lây nhiễm, nó có thể đã giật mất chính thứ có ý nghĩa. Vì thế phải thử các vi khuẩn sau khi xay: chúng có còn vỡ ra và cho phage không?

## Những con số thật

@fig:g2-01-blender-chart là thí nghiệm nổi tiếng ấy dưới dạng biểu đồ. Trước hết hãy nhìn điểm đầu của mỗi đường, rồi nhìn điểm cuối.

::: figure fig:g2-01-blender-chart {fig=g2-01-blender-chart width=1 alt="Biểu đồ đường. Trục ngang: thời gian chạy máy xay từ 0 tới 8 phút. Trục đứng: phần trăm, 0 tới 120. Ba đường. Sulfur-35 trong chất lỏng tăng nhanh từ khoảng 5 lên 73 ở 1,5 phút và kết thúc ở 81. Phosphorus-32 trong chất lỏng bắt đầu ở 16, đạt 30 ở phút thứ 2 và kết thúc ở 36. Vi khuẩn nhiễm vẫn sinh phage ở trong khoảng 86 tới 111 và kết thúc ở 94."}
Những gì rời khỏi tế bào khi máy xay chạy. Chúng tôi đọc các điểm từ Hình 1 của bài báo năm 1952 rồi vẽ lại, nên mỗi điểm có thể lệch một hoặc hai đơn vị.
:::

::: evidence ev:g2-01-blender (Phần lớn vỏ ở ngoài, phần lớn DNA vào trong)
*Câu hỏi.* Phần nào của phage vào tế bào, protein hay DNA?

*Phương pháp.* Các phage mang ³⁵S hoặc ³²P bám vào vi khuẩn. Máy xay chạy tới 8 phút. Máy li tâm tách tế bào khỏi chất lỏng, và người ta đếm nhãn trong mỗi phần.

*Đối chứng.* Các mẫu không hề qua máy xay, và phép đếm những vi khuẩn nhiễm vẫn còn cho được phage.

*Kết quả.* Máy xay làm bong ra 75 tới 80 phần trăm sulfur, và 21 tới 35 phần trăm phosphorus. Gần như mọi vi khuẩn nhiễm vẫn tiếp tục cho phage. Trong số sulfur của phage bố mẹ, chưa tới 1 phần trăm có trong các phage mới. Với phosphorus của chúng, con số là 30 phần trăm hoặc hơn [@hershey1952].

*Loại trừ.* Rằng cả con phage đi vào, và rằng phần lớn protein của nó cần có mặt bên trong.

*Còn bỏ ngỏ.* Phần sulfur không bong ra, và liệu có một chút gì khác đi vào cùng DNA hay không.
:::

Hãy đọc lại hai con số cuối, vì chúng mạnh hơn những con số nổi tiếng. Gene là thứ mà bố mẹ trao cho con cháu. Các phage mới có những nguyên tử phosphorus của bố mẹ, và hầu như không có sulfur của bố mẹ.

## Phần không khớp

Sách học thường nói rằng sulfur ở lại bên ngoài và phosphorus đi vào trong. Bài báo không nói như vậy. Đây là những chỗ chưa gọn của nó.

*Một phần năm số sulfur ở lại với tế bào.* Máy xay lấy đi 75 tới 80 phần trăm, nên vẫn còn 20 tới 25 phần trăm. Phần ấy đã đi vào, hay chỉ bám bên ngoài? Một phép thử thứ hai giúp trả lời. Người ta để cả hai mẻ tế bào đi tới cùng, một mẻ đã bị giật vỏ và một mẻ không bị xử lí như thế. Trong phần chất lỏng chứa nhiều phage mới nhất có 0,7 phần trăm sulfur cũ ở trường hợp thứ nhất, và 9,4 phần trăm ở trường hợp thứ hai. Các vỏ cũ bám trên tế bào lẫn vào giữa những phage mới, và máy xay lấy chúng đi. Vậy phần lớn sulfur trông như được di truyền chỉ là chất bẩn ở bên ngoài.

*Một phần phosphorus bong ra.* Trong 21 tới 35 phần trăm ấy, khoảng một nửa bong ra mà không cần máy xay. Nó có thể đến từ những phage đã bám nhưng không hề tiêm. Các tác giả có một phép thử cho việc này. Phage xử lí bằng formaldehyde vẫn bám, nhưng không tiêm được. Từ những phage ấy máy xay lấy đi 70 phần trăm phosphorus.

*Quá nhiều phage thì hỏng việc.* Với 0,6 phage cho mỗi tế bào, 16 phần trăm sulfur đã ở trong chất lỏng trước khi máy xay chạy. Với 6 phage cho mỗi tế bào, con số là 46 phần trăm. Vậy kết quả phụ thuộc vào cách làm thí nghiệm, và các tác giả đã nói rõ cách làm.

*Không phải mọi sulfur đều là phage.* Khoảng một phần năm sulfur trong các chế phẩm của họ thuộc về những mảnh thành tế bào và màng.

Vậy chúng ta được phép chắc chắn tới đâu? Một lần nữa, các tác giả thận trọng hơn danh tiếng của mình. Về protein, những dòng cuối của họ nói rằng nó "có lẽ không có chức năng gì trong sự sinh trưởng của phage bên trong tế bào", và về DNA rằng nó "có một chức năng nào đó". Họ viết thêm rằng "không nên rút ra những suy luận hoá học xa hơn từ các thí nghiệm được trình bày" [@hershey1952].

::: pitfall pit:g2-01-cleaner (Nổi tiếng không có nghĩa là gọn gàng)
Máy xay để lại một phần năm protein không giải thích được. Những sợi của Avery không cho dấu hiệu protein nào trong các phép thử. Thế nhưng thí nghiệm năm 1952 mới là thí nghiệm hay được cho là đã thuyết phục mọi người. Nó đến muộn hơn, khi nhiều người đã bắt đầu nghĩ tới DNA. Nó dùng một sinh vật khác và một phương pháp khác, và nó chỉ về cùng một hướng. Hai lập luận khác nhau có những lỗ hổng khác nhau thì đáng giá hơn một lập luận lặp lại hai lần.
:::

::: check chk:g2-01-why-not-carbon
Vì sao Hershey và Chase không đánh dấu phage bằng carbon phóng xạ?
:::

::: check chk:g2-01-survival-line
Trong @fig:g2-01-blender-chart, đường của các vi khuẩn nhiễm nằm quanh 100. Bạn sẽ phải nói gì nếu nó tụt xuống 20 cùng lúc với lúc sulfur tăng lên?
:::

::: check chk:g2-01-parents-atoms
Chưa tới 1 phần trăm sulfur cũ và 30 phần trăm phosphorus cũ hoặc hơn được tìm thấy trong các phage mới. Vì sao với phosphorus con số không phải là 100 phần trăm, ngay cả khi DNA là thứ duy nhất được di truyền?
:::
