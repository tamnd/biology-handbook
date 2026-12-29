---
title: Sanger đọc các chữ cái
source: content/F9-history-of-biology/13-genomes-and-machines/01-sanger-reads-the-letters.md
source_hash: "35dcc60b"
translator: agent:f9-ch13
reviewed_by: ""
---

Hãy hình dung một tấm phim X quang giơ lên trước ánh sáng. Nó có bốn làn, và trong các làn là những vạch ngắn đậm, vạch này nằm trên vạch kia. Người đọc đặt ngón tay lên vạch thấp nhất và gọi tên chữ cái của làn ấy. Rồi ngón tay chuyển lên vạch kế tiếp. Đó là cách người ta đọc [[dna>|DNA]] từ cuối những năm 1970, và @fig:f9-13-four-lanes cho thấy một tấm phim như thế ra đời như thế nào [@heather2016].

Từ năm 1953, các nhà sinh học đã biết rằng thứ tự của bốn base mang thông điệp, và đến giữa những năm 1960 họ dịch được thông điệp ấy, mỗi lần ba chữ. Nhưng không ai đọc được thứ tự trong một đoạn DNA tự nhiên. Một protein được ghép từ hai mươi loại mảnh, nên nhà hoá học có thể cắt nó ở một loại và thu được những đoạn khác hẳn nhau. Chính Sanger đã đọc protein insulin theo cách đó, và Tập M1 kể lại chuyện này. DNA chỉ có bốn loại mảnh, lặp lại hàng nghìn lần, và đoạn nào trông cũng gần giống đoạn nào.

Lối vào là để một enzyme làm việc. Thực khuẩn thể, hay phage, là virus của vi khuẩn. DNA của phage lambda có một mạch đơn gồm mười hai base ở mỗi đầu. Năm 1968, Ray Wu và Dale Kaiser lấp các đầu này bằng DNA polymerase, enzyme sao chép DNA, cùng với các base phóng xạ, và đo mỗi loại base đã vào bao nhiêu. Năm 1970 Wu, lúc này ở Đại học Cornell, đọc được 8 trong 12 chữ đầu tiên bằng cách thêm các base theo từng bộ đã chọn [@heather2016; @xue2016]. Một enzyme buộc phải đi theo thứ tự thì cũng có thể bị buộc phải nói ra thứ tự.

Frederick Sanger làm việc ở Cambridge, trong một phòng thí nghiệm của Hội đồng Nghiên cứu Y khoa Anh. Cùng Alan Coulson, ông dùng enzyme ấy trong tám phản ứng riêng, phương pháp "cộng và trừ" năm 1975. Tháng 2 năm 1977, ông và tám đồng tác giả công bố thứ tự của khoảng 5 375 nucleotide, toàn bộ DNA của phage phiX174. Trong đó có một điều bất ngờ: hai cặp gene nằm trên cùng một đoạn DNA. Tế bào đọc cùng những chữ ấy theo hai nhịp ba khác nhau và được hai protein khác nhau [@sanger1977phix].

::: example ex:f9-13-two-frames (Một đoạn, hai protein)
Đây là các chữ từ 567 đến 584 của phiX174, theo bản ghi hiện nay: TATGGTACGCTGGACTTT [@ena-j02482]. Gene D đọc từ chữ thứ nhất: TAT GGT ACG CTG GAC TTT. Theo [[genetic-code>|mã di truyền]], đó là tyrosine, glycine, threonine, leucine, aspartic acid, phenylalanine.

Gene E bắt đầu muộn hơn một chữ, ở ATG: ATG GTA CGC TGG ACT và cứ thế. Đó là methionine, valine, arginine, tryptophan, threonine. Hai protein dùng chung các chữ mà ở đây không có amino acid nào khớp nhau. Bây giờ hãy nghĩ đến việc một chữ bị thay đổi. Nó có thể làm cả hai protein thay đổi cùng lúc.
:::

Cũng trong năm ấy, Sanger, Steven Nicklen và Coulson mô tả một cách khác. Theo lời chính họ, cách này nhanh hơn và chính xác hơn [@sanger1977dideoxy]. Cũng năm ấy, Allan Maxam và Walter Gilbert ở Hoa Kì công bố một phương pháp cắt DNA bằng hoá chất, và lúc đầu nhiều phòng thí nghiệm dùng cách của họ hơn [@maxam1977; @heather2016]. Về sau, cách của Sanger dễ giao cho máy hơn.

::: mechanism mech:f9-13-four-lanes (Bốn làn cho ra thứ tự như thế nào)
1. Một đoạn DNA ngắn, gọi là đoạn mồi, bám lên mạch mà bạn muốn đọc. DNA polymerase nối thêm vào nó từng base một. Một ít base mang nguyên tử phóng xạ.
2. Hỗn hợp nằm trong bốn ống. Mỗi ống còn có một ít bản giả của một loại base. Base giả lắp vừa, nhưng base kế tiếp không gắn vào nó được. Vì vậy chuỗi dừng ở đó.
3. Base giả thì hiếm, nên trong mỗi ống, chuỗi dừng ở những chỗ khác nhau trên những phân tử khác nhau. Ống có A giả chứa các chuỗi đủ mọi độ dài kết thúc bằng A.
4. Một điện trường kéo các chuỗi đi qua một tấm gel, cạnh nhau trong bốn làn. Chuỗi ngắn chạy nhanh hơn. Tấm phim cho một vạch ứng với mỗi độ dài, và bạn đọc các vạch từ dưới lên trên.

::: figure fig:f9-13-four-lanes {fig=f9-13-four-lanes width=1 alt="Bốn ô hình. Ô thứ nhất: một đoạn mồi ngắn nằm trên một mạch dài, mũi tên chỉ chiều mọc dài. Ô thứ hai: chuỗi kết thúc bằng một khối xám ghi chữ dừng. Ô thứ ba: bốn ống ghi A, C, G và T chứa các chuỗi dài ngắn khác nhau. Ô thứ tư: tấm phim có bốn làn với mười hai vạch ở mười hai độ cao; mũi tên bên cạnh chỉ lên. Từ dưới lên, các vạch nằm ở các làn G, A, G, T, T, T, T, A, T, C, G, C."}
Từ một chuỗi đang mọc dài đến một tấm phim. Hãy đọc ô 4 từ dưới lên: GAGTTTTATCGC. Đây là mười hai chữ đầu tiên của phiX174 như bản ghi hiện nay của nó; các vạch được vẽ ra, không phải ảnh chụp. Không theo tỉ lệ.
:::
:::

Lần đọc đầu không phải lần cuối. Bản ghi năm 1977 có 5 375 chữ, còn bản ghi hiện nay có 5 386, sau một bài báo thứ hai của cùng nhóm năm 1978 [@ena-j02482]. Ti thể người cho biết nhiều hơn. Năm 1981, phòng thí nghiệm của Sanger đọc vòng DNA nhỏ của nó, 16 569 cặp base [@anderson1981]. Năm 1999, những người khác đọc lại đúng mẫu vật ấy. Họ sửa mười một chỗ. Tám chỗ là lỗi đọc. Ba chỗ đến từ DNA không thuộc về mẫu: hai từ bò, và một từ tế bào HeLa của Chương 10 [@ena-j01415]. Một trình tự là một kết quả, có lỗi như mọi kết quả khác.

Ai đã làm công việc này? Bài báo về phage có chín cái tên. Trong phòng thí nghiệm của Sanger, các kĩ thuật viên thường đứng trong danh sách tác giả, điều không phổ biến lúc bấy giờ [@maxsonjones2018]. Việc [[dna-sequencing>|giải trình tự DNA]] ngày nay bắt nguồn từ phương pháp này. Nhờ công trình ấy, Sanger cùng Gilbert nhận chung giải Nobel Hoá học năm 1980 [@xue2016]. Ray Wu không được nêu tên. Nhà sử học Lisa Onaga hỏi vì sao thí nghiệm tháng 3 năm 1970 của ông vắng mặt trong phần lớn các lời kể, dù không ai giấu nó đi [@onaga2014]. Năm 2007 Wu viết thư cho một tạp chí, xin được có tên trên tấm áp phích của họ về lịch sử giải trình tự [@xue2016]. Phần đóng góp của ông lớn đến đâu thì nay vẫn còn tranh luận.

::: check chk:f9-13-lane-t
Với một tấm phim, người ta quên ống có T giả, và làn ấy trống. Bạn thấy gì ở ba làn còn lại, và bạn còn đọc được bao nhiêu phần của thứ tự?
:::

::: check chk:f9-13-eleven
Hãy nêu hai loại lỗi khác nhau trong trình tự ti thể năm 1981. Nếu đọc lại lần thứ hai đúng ống mẫu ấy, loại lỗi nào sẽ không lộ ra?
:::
